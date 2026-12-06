/*
 * ams_tokenizer.c - a dependency free, single pass XML tokenizer.
 *
 * It is intentionally permissive: Android manifests are machine generated
 * and the analyzer must never abort on a slightly malformed document (the
 * Python driver reports parse warnings).  Structure that is required for
 * security analysis - element names, attribute names and values - is always
 * preserved.  The tokenizer validates the basics (well formed tags, quoted
 * attributes, balanced comments) and reports line/column positions.
 *
 * This file contains:
 *   - a streaming lexer (ams_lex / ams_sax_walk)
 *   - a DOM builder used by the manifest model (ams_parse_xml)
 *   - entity decoding with the five predefined XML entities plus numeric
 *     character references.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

typedef struct {
  const char *s;
  size_t n;
  size_t i;
  size_t line;
  size_t col;
  char *err;
  ams_token_cb cb;
  void *user;
  ams_buf *scratch; /* decoded values */
} lexer;

char *ams_strndup(const char *s, size_t n) {
  char *p = (char *)ams_alloc(n + 1);
  if (p == NULL) {
    return NULL;
  }
  if (n > 0 && s != NULL) {
    memcpy(p, s, n);
  }
  p[n] = '\0';
  return p;
}

char *ams_strdup_c(const char *s) { return ams_strndup(s, strlen(s)); }

static void lexer_error(lexer *L, const char *msg) {
  if (L->err != NULL) {
    return;
  }
  const char *format = "%s at line %zu, column %zu";
  size_t need = strlen(msg) + strlen(format) + 32;
  L->err = (char *)ams_alloc(need);
  if (L->err != NULL) {
    snprintf(L->err, need, format, msg, L->line, L->col);
  }
}

static int is_name_start(int c) {
  return isalpha(c) || c == '_' || c == ':' || c >= 0x80;
}

static int is_name_char(int c) {
  return isalnum(c) || c == '_' || c == ':' || c == '-' || c == '.' ||
         c >= 0x80;
}

static int is_ws(int c) {
  return c == ' ' || c == '\t' || c == '\r' || c == '\n';
}

static void advance(lexer *L, size_t k) {
  for (size_t x = 0; x < k && L->i < L->n; ++x) {
    if (L->s[L->i] == '\n') {
      L->line++;
      L->col = 1;
    } else {
      L->col++;
    }
    L->i++;
  }
}

/* Decode the five predefined entities and numeric character references.
 * Returns 0 on success, -1 when out of memory (unterminated refs are kept
 * verbatim, the document is still analysable). */
int ams_decode_entities(const char *in, size_t n, char **out, size_t *out_n) {
  char *buf = (char *)ams_alloc(n + 1);
  size_t o = 0;
  if (buf == NULL) {
    return -1;
  }
  for (size_t i = 0; i < n; ++i) {
    if (in[i] != '&') {
      buf[o++] = in[i];
      continue;
    }
    size_t semi = i + 1;
    size_t limit = i + 32 < n ? i + 32 : n;
    while (semi < limit && in[semi] != ';') {
      semi++;
    }
    if (semi >= limit || in[semi] != ';') {
      buf[o++] = in[i];
      continue;
    }
    size_t rl = semi - i - 1;
    const char *ref = in + i + 1;
    if (rl == 3 && memcmp(ref, "amp", 3) == 0) {
      buf[o++] = '&';
    } else if (rl == 2 && memcmp(ref, "lt", 2) == 0) {
      buf[o++] = '<';
    } else if (rl == 2 && memcmp(ref, "gt", 2) == 0) {
      buf[o++] = '>';
    } else if (rl == 4 && memcmp(ref, "quot", 4) == 0) {
      buf[o++] = '"';
    } else if (rl == 4 && memcmp(ref, "apos", 4) == 0) {
      buf[o++] = '\'';
    } else if (rl > 1 && ref[0] == '#') {
      unsigned long cp = 0;
      int ok = 1;
      if ((ref[1] == 'x' || ref[1] == 'X') && rl > 2) {
        for (size_t k = 2; k < rl; ++k) {
          int c = ref[k];
          if (!isxdigit(c)) {
            ok = 0;
            break;
          }
          cp = cp * 16 + (unsigned long)(isdigit(c) ? c - '0' : tolower(c) - 'a' + 10);
        }
      } else {
        for (size_t k = 1; k < rl; ++k) {
          int c = ref[k];
          if (!isdigit(c)) {
            ok = 0;
            break;
          }
          cp = cp * 10 + (unsigned long)(c - '0');
        }
      }
      if (!ok || cp == 0 || cp > 0x10FFFF) {
        for (size_t k = i; k <= semi; ++k) {
          buf[o++] = in[k];
        }
      } else if (cp < 0x80) {
        buf[o++] = (char)cp;
      } else if (cp < 0x800) {
        buf[o++] = (char)(0xC0 | (cp >> 6));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      } else if (cp < 0x10000) {
        buf[o++] = (char)(0xE0 | (cp >> 12));
        buf[o++] = (char)(0x80 | ((cp >> 6) & 0x3F));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      } else {
        buf[o++] = (char)(0xF0 | (cp >> 18));
        buf[o++] = (char)(0x80 | ((cp >> 12) & 0x3F));
        buf[o++] = (char)(0x80 | ((cp >> 6) & 0x3F));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      }
    } else {
      for (size_t k = i; k <= semi; ++k) {
        buf[o++] = in[k];
      }
    }
    i = semi;
  }
  buf[o] = '\0';
  *out = buf;
  *out_n = o;
  return 0;
}

/* Decode attributes in place inside `elem` (scratch allocations). */
static int decode_attrs(lexer *L, ams_attr *attrs, size_t count) {
  for (size_t k = 0; k < count; ++k) {
    char *decoded = NULL;
    size_t dn = 0;
    if (ams_decode_entities(attrs[k].value, strlen(attrs[k].value), &decoded,
                            &dn) != 0) {
      return AMS_ERR_MEM;
    }
    attrs[k].value = decoded;
    (void)L;
  }
  return AMS_OK;
}

static void free_attrs(ams_attr *attrs, size_t count) {
  if (attrs == NULL) {
    return;
  }
  for (size_t k = 0; k < count; ++k) {
    ams_free((void *)attrs[k].value);
    ams_free((void *)attrs[k].name);
  }
  ams_free(attrs);
}

/* Advance to the next token; returns 0 on success, -1 on fatal lex error. */
static int next_token(lexer *L, ams_token *tok, char **arena) {
  memset(tok, 0, sizeof(*tok));
  if (L->i >= L->n) {
    tok->type = AMS_TOK_EOF;
    return 0;
  }
  if (L->s[L->i] != '<') {
    size_t start = L->i, sl = L->line, sc = L->col;
    while (L->i < L->n && L->s[L->i] != '<') {
      advance(L, 1);
    }
    char *decoded = NULL;
    size_t dn = 0;
    if (ams_decode_entities(L->s + start, L->i - start, &decoded, &dn) != 0) {
      lexer_error(L, "out of memory");
      return -1;
    }
    *arena = decoded;
    tok->type = AMS_TOK_TEXT;
    tok->text = decoded;
    tok->text_len = dn;
    tok->line = sl;
    tok->column = sc;
    return 0;
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '!') {
    if (L->i + 3 < L->n && memcmp(L->s + L->i, "<!--", 4) == 0) {
      size_t start = L->i, sl = L->line, sc = L->col;
      advance(L, 4);
      for (;;) {
        if (L->i + 3 > L->n) {
          lexer_error(L, "unterminated comment");
          return -1;
        }
        if (memcmp(L->s + L->i, "-->", 3) == 0) {
          *arena = ams_strndup(L->s + start, L->i + 3 - start);
          advance(L, 3);
          break;
        }
        advance(L, 1);
      }
      tok->type = AMS_TOK_COMMENT;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
    if (L->i + 8 < L->n && memcmp(L->s + L->i, "<![CDATA[", 9) == 0) {
      size_t sl = L->line, sc = L->col;
      advance(L, 9);
      size_t start = L->i;
      for (;;) {
        if (L->i + 3 > L->n) {
          lexer_error(L, "unterminated CDATA section");
          return -1;
        }
        if (memcmp(L->s + L->i, "]]>", 3) == 0) {
          size_t body = L->i - start;
          *arena = ams_strndup(L->s + start, body);
          advance(L, 3);
          break;
        }
        advance(L, 1);
      }
      tok->type = AMS_TOK_CDATA;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
    /* DOCTYPE or other <! ... > */
    {
      size_t sl = L->line, sc = L->col;
      size_t start = L->i;
      size_t depth = 0;
      while (L->i < L->n) {
        char c = L->s[L->i];
        if (c == '[') {
          depth++;
        } else if (c == ']') {
          if (depth > 0) {
            depth--;
          }
        } else if (c == '>' && depth == 0) {
          advance(L, 1);
          break;
        }
        advance(L, 1);
      }
      *arena = ams_strndup(L->s + start, L->i - start);
      tok->type = AMS_TOK_DOCTYPE;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '?') {
    size_t sl = L->line, sc = L->col;
    size_t start = L->i;
    advance(L, 2);
    while (L->i + 1 < L->n && !(L->s[L->i] == '?' && L->s[L->i + 1] == '>')) {
      advance(L, 1);
    }
    if (L->i + 1 >= L->n) {
      lexer_error(L, "unterminated processing instruction");
      return -1;
    }
    advance(L, 2);
    *arena = ams_strndup(L->s + start, L->i - start);
    tok->type = AMS_TOK_DECL;
    tok->text = *arena;
    tok->text_len = strlen(*arena);
    tok->line = sl;
    tok->column = sc;
    return 0;
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '/') {
    size_t sl = L->line, sc = L->col;
    advance(L, 2);
    size_t start = L->i;
    while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    size_t name_len = L->i - start;
    while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    if (L->i >= L->n || L->s[L->i] != '>') {
      lexer_error(L, "malformed closing tag");
      return -1;
    }
    advance(L, 1);
    tok->type = AMS_TOK_END;
    tok->name = ams_strndup(L->s + start, name_len);
    tok->name_len = name_len;
    tok->line = sl;
    tok->column = sc;
    return 0;
  }

  /* start tag */
  {
    size_t sl = L->line, sc = L->col;
    advance(L, 1);
    size_t start = L->i;
    if (L->i >= L->n || !is_name_start((unsigned char)L->s[L->i])) {
      lexer_error(L, "malformed start tag");
      return -1;
    }
    while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    size_t name_len = L->i - start;

    ams_attr *attrs = NULL;
    size_t count = 0, cap = 0;
    int self_closing = 0;

    for (;;) {
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n) {
        lexer_error(L, "unterminated start tag");
        free_attrs(attrs, count);
        ams_free((void *)tok->name);
        return -1;
      }
      if (L->s[L->i] == '>') {
        advance(L, 1);
        break;
      }
      if (L->s[L->i] == '/' && L->i + 1 < L->n && L->s[L->i + 1] == '>') {
        self_closing = 1;
        advance(L, 2);
        break;
      }
      if (L->s[L->i] == '/') { /* stray slash */
        advance(L, 1);
        continue;
      }
      size_t astart = L->i;
      if (!is_name_start((unsigned char)L->s[L->i]) &&
          !isdigit((unsigned char)L->s[L->i])) {
        lexer_error(L, "malformed attribute name");
        free_attrs(attrs, count);
        return -1;
      }
      while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      size_t an = L->i - astart;
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n || L->s[L->i] != '=') {
        lexer_error(L, "attribute without value");
        free_attrs(attrs, count);
        return -1;
      }
      advance(L, 1);
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n || (L->s[L->i] != '"' && L->s[L->i] != '\'')) {
        lexer_error(L, "unquoted attribute value");
        free_attrs(attrs, count);
        return -1;
      }
      char quote = L->s[L->i];
      advance(L, 1);
      size_t vstart = L->i;
      while (L->i < L->n && L->s[L->i] != quote) {
        advance(L, 1);
      }
      if (L->i >= L->n) {
        lexer_error(L, "unterminated attribute value");
        free_attrs(attrs, count);
        return -1;
      }
      size_t vn = L->i - vstart;
      advance(L, 1);

      if (count == cap) {
        size_t ncap = cap == 0 ? 8 : cap * 2;
        ams_attr *na = (ams_attr *)ams_realloc(attrs, ncap * sizeof(ams_attr));
        if (na == NULL) {
          free_attrs(attrs, count);
          return -1;
        }
        attrs = na;
        cap = ncap;
      }
      attrs[count].name = ams_strndup(L->s + astart, an);
      attrs[count].value = ams_strndup(L->s + vstart, vn);
      count++;
    }

    tok->type = AMS_TOK_START;
    tok->name = ams_strndup(L->s + start, name_len);
    tok->name_len = name_len;
    tok->self_closing = self_closing;
    tok->attrs = attrs;
    tok->attr_count = count;
    tok->line = sl;
    tok->column = sc;
    if (decode_attrs(L, attrs, count) != AMS_OK) {
      return -1;
    }
    return 0;
  }
}

/* Free allocations attached to a token produced by next_token. */
static void token_release(ams_token *tok, char *arena) {
  if (tok->type == AMS_TOK_START) {
    free_attrs((ams_attr *)tok->attrs, tok->attr_count);
    tok->attrs = NULL;
    tok->attr_count = 0;
    ams_free((void *)tok->name);
  } else if (tok->type == AMS_TOK_END) {
    ams_free((void *)tok->name);
  }
  if (arena != NULL) {
    ams_free(arena);
  }
}

int ams_sax_walk(const char *xml, size_t len, ams_token_cb cb, void *user,
                 char **err) {
  lexer L;
  memset(&L, 0, sizeof(L));
  L.s = xml;
  L.n = len;
  L.i = 0;
  L.line = 1;
  L.col = 1;
  if (len >= 3 && (unsigned char)xml[0] == 0xEF &&
      (unsigned char)xml[1] == 0xBB && (unsigned char)xml[2] == 0xBF) {
    advance(&L, 3);
  }
  int depth = 0;
  for (;;) {
    ams_token tok;
    char *arena = NULL;
    if (next_token(&L, &tok, &arena) != 0) {
      if (err != NULL) {
        *err = L.err != NULL ? L.err : ams_strdup_c("parse error");
      } else {
        ams_free(L.err);
      }
      return AMS_ERR_PARSE;
    }
    if (tok.type == AMS_TOK_EOF) {
      break;
    }
    if (tok.type == AMS_TOK_START) {
      if (!tok.self_closing) {
        depth++;
      }
    } else if (tok.type == AMS_TOK_END) {
      depth--;
    }
    if (cb != NULL && cb(&tok, user) != 0) {
      token_release(&tok, arena);
      if (err != NULL) {
        *err = ams_strdup_c("callback aborted parse");
      }
      return AMS_ERR_PARSE;
    }
    token_release(&tok, arena);
  }
  ams_token eof;
  memset(&eof, 0, sizeof(eof));
  eof.type = AMS_TOK_EOF;
  eof.line = L.line;
  eof.column = L.col;
  if (cb != NULL) {
    cb(&eof, user);
  }
  return AMS_OK;
}

int ams_lex(const char *xml, size_t len, ams_token_cb cb, void *user,
            char **err_out) {
  return ams_sax_walk(xml, len, cb, user, err_out);
}

/* ------------------------------------------------------------------ */
/* DOM builder                                                          */
/* ------------------------------------------------------------------ */
void ams_node_free(ams_node *n) {
  if (n == NULL) {
    return;
  }
  for (size_t k = 0; k < n->child_count; ++k) {
    ams_node_free(n->children[k]);
  }
  ams_free(n->children);
  for (size_t k = 0; k < n->attr_count; ++k) {
    ams_free((void *)n->attrs[k].name);
    ams_free((void *)n->attrs[k].value);
  }
  ams_free(n->attrs);
  ams_free(n->name);
  ams_free(n->text);
  ams_free(n);
}

void ams_doc_free(ams_doc *doc) {
  if (doc == NULL) {
    return;
  }
  ams_node_free(doc->root);
  doc->root = NULL;
  ams_free(doc->doctype_present);
  doc->doctype_present = NULL;
}

typedef struct {
  ams_node *current;
  ams_node **stack;
  size_t depth;
  size_t cap;
  ams_buf text;
  int has_root;
} dom_state;

static ams_node *new_node(ams_node_kind kind, size_t line, size_t column) {
  ams_node *n = (ams_node *)ams_alloc(sizeof(ams_node));
  if (n == NULL) {
    return NULL;
  }
  memset(n, 0, sizeof(*n));
  n->kind = kind;
  n->line = line;
  n->column = column;
  return n;
}

static int add_child(ams_node *parent, ams_node *child) {
  if (parent->child_count == parent->child_cap) {
    size_t ncap = parent->child_cap == 0 ? 8 : parent->child_cap * 2;
    ams_node **nc =
        (ams_node **)ams_realloc(parent->children, ncap * sizeof(ams_node *));
    if (nc == NULL) {
      return AMS_ERR_MEM;
    }
    parent->children = nc;
    parent->child_cap = ncap;
  }
  parent->children[parent->child_count++] = child;
  return AMS_OK;
}

static int dom_flush_text(dom_state *S) {
  if (S->text.len == 0) {
    return AMS_OK;
  }
  size_t start = 0;
  while (start < S->text.len &&
         is_ws((unsigned char)S->text.data[start])) {
    start++;
  }
  size_t end = S->text.len;
  if (start == end) {
    S->text.len = 0;
    S->text.data[0] = '\0';
    return AMS_OK;
  }
  ams_node *t = new_node(AMS_NODE_TEXT, 0, 0);
  if (t == NULL) {
    return AMS_ERR_MEM;
  }
  t->text = ams_strndup(S->text.data + start, end - start);
  t->text_len = end - start;
  int rc = add_child(S->current, t);
  if (rc != AMS_OK) {
    ams_node_free(t);
    return rc;
  }
  S->text.len = 0;
  S->text.data[0] = '\0';
  return AMS_OK;
}

static int dom_cb(const ams_token *tok, void *user) {
  dom_state *S = (dom_state *)user;
  int rc;
  switch (tok->type) {
    case AMS_TOK_TEXT:
    case AMS_TOK_CDATA:
      if (S->current == NULL) {
        return 0;
      }
      return amsb_append(&S->text, tok->text, tok->text_len) == AMS_OK ? 0 : -1;
    case AMS_TOK_START: {
      if ((rc = dom_flush_text(S)) != AMS_OK) {
        return -1;
      }
      ams_node *n = new_node(AMS_NODE_ELEMENT, tok->line, tok->column);
      if (n == NULL) {
        return -1;
      }
      n->name = ams_strndup(tok->name, tok->name_len);
      n->self_closing = tok->self_closing;
      if (tok->attr_count > 0) {
        n->attrs = (ams_attr *)ams_alloc(tok->attr_count * sizeof(ams_attr));
        if (n->attrs == NULL) {
          ams_node_free(n);
          return -1;
        }
        for (size_t k = 0; k < tok->attr_count; ++k) {
          n->attrs[k].name = ams_strdup_c(tok->attrs[k].name);
          n->attrs[k].value = ams_strdup_c(tok->attrs[k].value);
        }
        n->attr_count = tok->attr_count;
      }
      if (S->current == NULL) {
        if (S->has_root) {
          /* multiple roots: attach to the first root to stay analysable */
          ams_node *root = S->stack[0];
          rc = add_child(root, n);
          if (rc != AMS_OK) {
            ams_node_free(n);
            return -1;
          }
        } else {
          S->stack[0] = n;
          S->depth = 1;
          S->has_root = 1;
          /* stay at document level; children attach when the tag closes */
        }
      } else {
        rc = add_child(S->current, n);
        if (rc != AMS_OK) {
          ams_node_free(n);
          return -1;
        }
      }
      if (!tok->self_closing) {
        if (S->depth == S->cap) {
          size_t ncap = S->cap == 0 ? 16 : S->cap * 2;
          ams_node **ns =
              (ams_node **)ams_realloc(S->stack, ncap * sizeof(ams_node *));
          if (ns == NULL) {
            return -1;
          }
          S->stack = ns;
          S->cap = ncap;
        }
        if (S->has_root && S->depth == 1 && S->stack[0] == n) {
          /* the root itself was just opened: remain at document level */
        } else {
          S->stack[S->depth++] = n;
        }
        S->current = n;
      }
      return 0;
    }
    case AMS_TOK_END: {
      if ((rc = dom_flush_text(S)) != AMS_OK) {
        return -1;
      }
      /* pop until matching name (tolerant of unbalanced input) */
      if (S->depth == 0) {
        return 0;
      }
      if (S->current != NULL && S->current->name != NULL &&
          tok->name_len == strlen(S->current->name) &&
          memcmp(S->current->name, tok->name, tok->name_len) == 0) {
        /* keep stack[0] as the root; NULL current denotes "document root" */
        if (S->depth > 1 && S->stack[S->depth - 1] == S->current) {
          S->depth--;
        }
        S->current = S->depth > 1 ? S->stack[S->depth - 1] : NULL;
        return 0;
      }
      for (size_t k = S->depth; k > 0; --k) {
        ams_node *c = S->stack[k - 1];
        if (c->name != NULL && tok->name_len == strlen(c->name) &&
            memcmp(c->name, tok->name, tok->name_len) == 0) {
          S->depth = k - 1;
          if (S->depth < 1) {
            S->depth = 1;
          }
          S->current = S->depth > 1 ? S->stack[S->depth - 1] : NULL;
          return 0;
        }
      }
      return 0;
    }
    default:
      return 0;
  }
}

int ams_parse_xml(const char *xml, size_t len, ams_doc *out, char **err) {
  dom_state S;
  memset(&S, 0, sizeof(S));
  memset(out, 0, sizeof(*out));
  if (amsb_init(&S.text, 256) != AMS_OK) {
    return AMS_ERR_MEM;
  }
  S.cap = 16;
  S.stack = (ams_node **)ams_alloc(S.cap * sizeof(ams_node *));
  if (S.stack == NULL) {
    amsb_free(&S.text);
    return AMS_ERR_MEM;
  }
  int rc = ams_sax_walk(xml, len, dom_cb, &S, err);
  amsb_free(&S.text);
  if (rc != AMS_OK) {
    ams_free(S.stack);
    return rc;
  }
  if (S.depth > 0) {
    out->root = S.stack[0];
  }
  ams_free(S.stack);
  if (out->root == NULL) {
    if (err != NULL && *err == NULL) {
      *err = ams_strdup_c("document has no root element");
    }
    return AMS_ERR_PARSE;
  }
  return AMS_OK;
}

/* ------------------------------------------------------------------ */
/* Attribute lookups                                                    */
/* ------------------------------------------------------------------ */
const char *ams_attr_get(const ams_node *n, const char *name) {
  if (n == NULL) {
    return NULL;
  }
  for (size_t k = 0; k < n->attr_count; ++k) {
    if (n->attrs[k].name != NULL && strcmp(n->attrs[k].name, name) == 0) {
      return n->attrs[k].value;
    }
  }
  return NULL;
}

const char *ams_attr_get_suffixed(const ams_node *n, const char *local) {
  if (n == NULL) {
    return NULL;
  }
  size_t ln = strlen(local);
  for (size_t k = 0; k < n->attr_count; ++k) {
    const char *name = n->attrs[k].name;
    if (name == NULL) {
      continue;
    }
    const char *colon = strrchr(name, ':');
    const char *candidate = colon != NULL ? colon + 1 : name;
    if (strlen(candidate) == ln && strcmp(candidate, local) == 0) {
      return n->attrs[k].value;
    }
  }
  return NULL;
}
