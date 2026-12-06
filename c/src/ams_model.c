/*
 * ams_model.c - builds the normalized manifest model consumed by the Python
 * rule engine.
 *
 * The model is a JSON document:
 *
 * {
 *   "format": "android-manifest-model/1",
 *   "core": "1.0.0",
 *   "package": "com.example.app",
 *   "version_code": "12",
 *   "version_name": "1.2",
 *   "xml_ns": "http://schemas.android.com/apk/res/android",
 *   "uses_sdk": {"min": "21", "target": "33"},
 *   "application": { ... },
 *   "uses_permissions": [{"name": "...", "max_sdk": ".."}],
 *   "permissions": [{"name": "...", "protection_level": "normal",
 *                    "label": "...", "raw": {...}}],
 *   "components": [
 *      {"kind": "activity", "name": "...", "exported": "true",
 *       "permission": "...", "attributes": {...},
 *       "intent_filters": [{"actions": [], "categories": [],
 *                           "priority": "..."}],
 *       "authorities": "...", "grant_uri_permissions": "true",
 *       "read_permission": "...", "write_permission": "...",
 *       "path_permissions": [...]}
 *   ],
 *   "line_count": 123,
 *   "warnings": ["..."]
 * }
 *
 * Every attribute is emitted as a string exactly as written in the file so
 * the rule engine can distinguish "absent" from "false".  Namespace prefixes
 * are stripped for the attribute names the analyzer understands
 * (android:debuggable -> debuggable) but the full name is retained in
 * "raw_attributes" for provenance.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

#define COMPONENT_KINDS 4

static const char *const kComponentKinds[COMPONENT_KINDS] = {"activity",
                                                             "service",
                                                             "receiver",
                                                             "provider"};

typedef struct {
  ams_buf out;
  int first_child;
  const char *err;
} emitter;

static void emit_attr_map(ams_buf *b, const ams_node *n) {
  amsb_putc(b, '{');
  for (size_t k = 0; k < n->attr_count; ++k) {
    if (k > 0) {
      amsb_putc(b, ',');
    }
    amsb_json_str(b, n->attrs[k].name, strlen(n->attrs[k].name));
    amsb_putc(b, ':');
    amsb_json_str(b, n->attrs[k].value, strlen(n->attrs[k].value));
  }
  amsb_putc(b, '}');
}

/* Emit a compact map of the attributes the analyzer understands. */
static const char *const kPlainAttrs[] = {
    "name",           "exported",         "permission",
    "debuggable",     "allowBackup",      "usesCleartextTraffic",
    "networkSecurityConfig", "testOnly",  "minSdkVersion",
    "targetSdkVersion", "maxSdkVersion",  "grantUriPermissions",
    "readPermission", "writePermission",  "authorities",
    "protectionLevel", "requestLegacyExternalStorage",
    "usesCleartextTraffic", "extractNativeLibs", "allowClearUserData",
    "sharedUserId",   "process",          "label",
    "enabled",        "directBootAware",  "taskAffinity",
    "launchMode",     "parentActivityName", NULL};

static void emit_known_attrs(ams_buf *b, const ams_node *n) {
  int first = 1;
  amsb_putc(b, '{');
  for (size_t k = 0; n != NULL && k < n->attr_count; ++k) {
    const char *name = n->attrs[k].name;
    const char *local = strrchr(name, ':');
    local = local != NULL ? local + 1 : name;
    int wanted = 0;
    for (size_t w = 0; kPlainAttrs[w] != NULL; ++w) {
      if (strcmp(local, kPlainAttrs[w]) == 0) {
        wanted = 1;
        break;
      }
    }
    if (!wanted) {
      continue;
    }
    /* later duplicates win, matching Android's last-one-wins parsing */
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_json_str(b, local, strlen(local));
    amsb_putc(b, ':');
    amsb_json_str(b, n->attrs[k].value, strlen(n->attrs[k].value));
  }
  amsb_putc(b, '}');
}

static int emit_intent_filters(ams_buf *b, const ams_node *component) {
  int first = 1;
  amsb_putc(b, '[');
  for (size_t k = 0; k < component->child_count; ++k) {
    const ams_node *c = component->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "intent-filter") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    const char *prio = ams_attr_get_suffixed(c, "priority");
    const char *auto_verify = ams_attr_get_suffixed(c, "autoVerify");
    amsb_puts(b, "\"priority\":");
    if (prio != NULL) {
      amsb_json_str(b, prio, strlen(prio));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"auto_verify\":");
    if (auto_verify != NULL) {
      amsb_json_str(b, auto_verify, strlen(auto_verify));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"actions\":[");
    int fa = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "action") != 0) {
        continue;
      }
      const char *nm = ams_attr_get_suffixed(g, "name");
      if (nm == NULL) {
        continue;
      }
      if (!fa) {
        amsb_putc(b, ',');
      }
      fa = 0;
      amsb_json_str(b, nm, strlen(nm));
    }
    amsb_puts(b, "],\"categories\":[");
    int fc = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "category") != 0) {
        continue;
      }
      const char *nm = ams_attr_get_suffixed(g, "name");
      if (nm == NULL) {
        continue;
      }
      if (!fc) {
        amsb_putc(b, ',');
      }
      fc = 0;
      amsb_json_str(b, nm, strlen(nm));
    }
    amsb_puts(b, "],\"data\":[");
    int fd = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "data") != 0) {
        continue;
      }
      if (!fd) {
        amsb_putc(b, ',');
      }
      fd = 0;
      amsb_putc(b, '{');
      int fk = 1;
      for (size_t a = 0; a < g->attr_count; ++a) {
        const char *name = g->attrs[a].name;
        const char *local = strrchr(name, ':');
        local = local != NULL ? local + 1 : name;
        if (!fk) {
          amsb_putc(b, ',');
        }
        fk = 0;
        amsb_json_str(b, local, strlen(local));
        amsb_putc(b, ':');
        amsb_json_str(b, g->attrs[a].value, strlen(g->attrs[a].value));
      }
      amsb_putc(b, '}');
    }
    amsb_puts(b, "]}");
  }
  amsb_putc(b, ']');
  return AMS_OK;
}

static int emit_data_elements(ams_buf *b, const ams_node *provider) {
  int first = 1;
  amsb_putc(b, '[');
  for (size_t k = 0; k < provider->child_count; ++k) {
    const ams_node *c = provider->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "path-permission") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    emit_known_attrs(b, c);
  }
  amsb_putc(b, ']');
  return AMS_OK;
}

static void emit_component(ams_buf *b, const ams_node *n, const char *kind) {
  amsb_putc(b, '{');
  amsb_puts(b, "\"kind\":");
  amsb_json_str(b, kind, strlen(kind));
  amsb_puts(b, ",\"name\":");
  const char *name = ams_attr_get_suffixed(n, "name");
  if (name != NULL) {
    amsb_json_str(b, name, strlen(name));
  } else {
    amsb_puts(b, "null");
  }
  amsb_puts(b, ",\"attributes\":");
  emit_known_attrs(b, n);
  amsb_puts(b, ",\"raw_attributes\":");
  emit_attr_map(b, n);
  amsb_puts(b, ",\"line\":");
  amsb_printf(b, "%zu", n->line);
  amsb_puts(b, ",\"intent_filters\":");
  emit_intent_filters(b, n);
  amsb_puts(b, ",\"path_permissions\":");
  emit_data_elements(b, n);
  amsb_putc(b, '}');
}

/* Find the application node directly below the manifest root. */
static const ams_node *find_child(const ams_node *root, const char *name) {
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind == AMS_NODE_ELEMENT && c->name != NULL &&
        strcmp(c->name, name) == 0) {
      return c;
    }
  }
  return NULL;
}

static char *manifest_to_json(const ams_doc *doc, const char *xml,
                              size_t xml_len) {
  ams_buf *b = (ams_buf *)ams_alloc(sizeof(ams_buf));
  if (b == NULL) {
    return NULL;
  }
  if (amsb_init(b, xml_len / 2 + 4096) != AMS_OK) {
    ams_free(b);
    return NULL;
  }
  const ams_node *root = doc->root;

  amsb_puts(b, "{\"format\":\"android-manifest-model/1\",\"core\":");
  amsb_json_str(b, AMS_CORE_VERSION, strlen(AMS_CORE_VERSION));

  amsb_puts(b, ",\"root_element\":");
  if (root != NULL && root->name != NULL) {
    amsb_json_str(b, root->name, strlen(root->name));
  } else {
    amsb_puts(b, "null");
  }

  const char *pkg = ams_attr_get_suffixed(root, "package");
  amsb_puts(b, ",\"package\":");
  if (pkg != NULL) {
    amsb_json_str(b, pkg, strlen(pkg));
  } else {
    amsb_puts(b, "null");
  }
  const char *vc = ams_attr_get_suffixed(root, "versionCode");
  amsb_puts(b, ",\"version_code\":");
  if (vc != NULL) {
    amsb_json_str(b, vc, strlen(vc));
  } else {
    amsb_puts(b, "null");
  }
  const char *vn = ams_attr_get_suffixed(root, "versionName");
  amsb_puts(b, ",\"version_name\":");
  if (vn != NULL) {
    amsb_json_str(b, vn, strlen(vn));
  } else {
    amsb_puts(b, "null");
  }
  const char *xmlns = ams_attr_get(root, "xmlns:android");
  amsb_puts(b, ",\"xml_ns\":");
  if (xmlns != NULL) {
    amsb_json_str(b, xmlns, strlen(xmlns));
  } else {
    amsb_puts(b, "null");
  }

  /* uses-sdk */
  const ams_node *sdk = find_child(root, "uses-sdk");
  amsb_puts(b, ",\"uses_sdk\":");
  if (sdk != NULL) {
    amsb_puts(b, "{\"min\":");
    const char *mn = ams_attr_get_suffixed(sdk, "minSdkVersion");
    if (mn != NULL) {
      amsb_json_str(b, mn, strlen(mn));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"target\":");
    const char *tg = ams_attr_get_suffixed(sdk, "targetSdkVersion");
    if (tg != NULL) {
      amsb_json_str(b, tg, strlen(tg));
    } else {
      amsb_puts(b, "null");
    }
    amsb_putc(b, '}');
  } else {
    amsb_puts(b, "null");
  }

  /* application */
  const ams_node *app = find_child(root, "application");
  amsb_puts(b, ",\"application\":");
  if (app != NULL) {
    amsb_puts(b, "{\"attributes\":");
    emit_known_attrs(b, app);
    amsb_puts(b, ",\"raw_attributes\":");
    emit_attr_map(b, app);
    amsb_puts(b, ",\"line\":");
    amsb_printf(b, "%zu", app->line);
    amsb_puts(b, ",\"activities_count\":");
    size_t counts[COMPONENT_KINDS] = {0, 0, 0, 0};
    for (size_t k = 0; k < app->child_count; ++k) {
      const ams_node *c = app->children[k];
      if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
        continue;
      }
      for (int j = 0; j < COMPONENT_KINDS; ++j) {
        if (strcmp(c->name, kComponentKinds[j]) == 0) {
          counts[j]++;
        }
      }
    }
    amsb_printf(b, "%zu,\"services_count\":%zu,\"receivers_count\":%zu,"
                   "\"providers_count\":%zu",
                counts[0], counts[1], counts[2], counts[3]);
    amsb_putc(b, '}');
  } else {
    amsb_puts(b, "null");
  }

  /* uses-permission (+ aliases) */
  amsb_puts(b, ",\"uses_permissions\":[");
  int first = 1;
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
      continue;
    }
    if (strcmp(c->name, "uses-permission") != 0 &&
        strcmp(c->name, "uses-permission-sdk-23") != 0 &&
        strcmp(c->name, "uses-permission-sdk-m") != 0) {
      continue;
    }
    const char *nm = ams_attr_get_suffixed(c, "name");
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    amsb_puts(b, "\"name\":");
    if (nm != NULL) {
      amsb_json_str(b, nm, strlen(nm));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"element\":");
    amsb_json_str(b, c->name, strlen(c->name));
    const char *mx = ams_attr_get_suffixed(c, "maxSdkVersion");
    amsb_puts(b, ",\"max_sdk\":");
    if (mx != NULL) {
      amsb_json_str(b, mx, strlen(mx));
    } else {
      amsb_puts(b, "null");
    }
    amsb_putc(b, '}');
  }
  amsb_puts(b, "]");

  /* custom permissions */
  amsb_puts(b, ",\"permissions\":[");
  first = 1;
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "permission") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    const char *nm = ams_attr_get_suffixed(c, "name");
    const char *pl = ams_attr_get_suffixed(c, "protectionLevel");
    amsb_puts(b, "\"name\":");
    if (nm != NULL) {
      amsb_json_str(b, nm, strlen(nm));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"protection_level\":");
    if (pl != NULL) {
      amsb_json_str(b, pl, strlen(pl));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"line\":");
    amsb_printf(b, "%zu", c->line);
    amsb_putc(b, '}');
  }
  amsb_puts(b, "]");

  /* components */
  amsb_puts(b, ",\"components\":[");
  first = 1;
  if (app != NULL) {
    for (size_t k = 0; k < app->child_count; ++k) {
      const ams_node *c = app->children[k];
      if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
        continue;
      }
      const char *kind = NULL;
      for (int j = 0; j < COMPONENT_KINDS; ++j) {
        if (strcmp(c->name, kComponentKinds[j]) == 0) {
          kind = kComponentKinds[j];
          break;
        }
      }
      if (kind == NULL) {
        continue;
      }
      if (!first) {
        amsb_putc(b, ',');
      }
      first = 0;
      emit_component(b, c, kind);
    }
  }
  amsb_puts(b, "]");

  /* stats */
  size_t lines = 0;
  for (size_t k = 0; k < xml_len; ++k) {
    if (xml[k] == '\n') {
      lines++;
    }
  }
  if (xml_len > 0 && xml[xml_len - 1] != '\n') {
    lines++;
  }
  amsb_printf(b, ",\"line_count\":%zu,\"byte_count\":%zu", lines, xml_len);
  amsb_puts(b, ",\"tokenizer\":\"c-ams-1.0\"}");

  char *out = b->data;
  b->data = NULL;
  amsb_free(b);
  ams_free(b);
  return out;
}

int ams_model_from_string(const char *xml, size_t len, char **json_out,
                          char **err_out) {
  ams_doc doc;
  char *err = NULL;
  if (json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  if (xml == NULL) {
    if (err_out != NULL) {
      *err_out = ams_strdup_c("no XML input");
    }
    return AMS_ERR_ARG;
  }
  int rc = ams_parse_xml(xml, len, &doc, &err);
  if (rc != AMS_OK) {
    if (err_out != NULL) {
      *err_out = err;
    } else {
      ams_free(err);
    }
    return rc;
  }
  if (doc.root == NULL || doc.root->name == NULL ||
      strcmp(doc.root->name, "manifest") != 0) {
    ams_doc_free(&doc);
    if (err_out != NULL) {
      *err_out = ams_strdup_c(
          "root element is not <manifest>; is this an AndroidManifest.xml?");
    }
    return AMS_ERR_PARSE;
  }
  *json_out = manifest_to_json(&doc, xml, len);
  ams_doc_free(&doc);
  if (*json_out == NULL) {
    return AMS_ERR_MEM;
  }
  return AMS_OK;
}

int ams_model_from_file(const char *path, char **json_out, char **err_out) {
  FILE *fp;
  long size;
  char *buf;
  size_t got;
  int rc;
  if (path == NULL || json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  fp = fopen(path, "rb");
  if (fp == NULL) {
    if (err_out != NULL) {
      *err_out = ams_strdup_c("cannot open manifest file");
    }
    return AMS_ERR_IO;
  }
  if (fseek(fp, 0, SEEK_END) != 0 || (size = ftell(fp)) < 0 ||
      fseek(fp, 0, SEEK_SET) != 0) {
    fclose(fp);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("cannot determine manifest size");
    }
    return AMS_ERR_IO;
  }
  if ((size_t)size > 64u * 1024u * 1024u) {
    fclose(fp);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("manifest larger than 64 MiB, refusing");
    }
    return AMS_ERR_ARG;
  }
  buf = (char *)ams_alloc((size_t)size + 1);
  if (buf == NULL) {
    fclose(fp);
    return AMS_ERR_MEM;
  }
  got = fread(buf, 1, (size_t)size, fp);
  fclose(fp);
  buf[got] = '\0';
  if (got < 4) {
    ams_free(buf);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("manifest is empty or truncated");
    }
    return AMS_ERR_PARSE;
  }
  if ((unsigned char)buf[0] == 0x03 && (unsigned char)buf[1] == 0x00 &&
      (unsigned char)buf[2] == 0x08 && (unsigned char)buf[3] == 0x00) {
    ams_free(buf);
    if (err_out != NULL) {
      *err_out = ams_strdup_c(
          "binary (AXML) manifest detected - extract the APK and use "
          "aapt2 dump xmltree, or pass the APK path to the analyzer");
    }
    return AMS_ERR_PARSE;
  }
  rc = ams_model_from_string(buf, got, json_out, err_out);
  ams_free(buf);
  return rc;
}

/* ------------------------------------------------------------------ */
/* Streaming tokenizer to JSON (used by the C tokenizer tests)          */
/* ------------------------------------------------------------------ */
typedef struct {
  ams_buf *b;
  int first;
  int failed;
} tok_json_state;

static void tok_open(tok_json_state *S, const ams_token *t) {
  if (!S->first) {
    amsb_putc(S->b, ',');
  }
  S->first = 0;
  amsb_puts(S->b, "{\"type\":");
  amsb_printf(S->b, "%d", (int)t->type);
  amsb_puts(S->b, ",\"line\":");
  amsb_printf(S->b, "%zu", t->line);
  amsb_puts(S->b, ",\"column\":");
  amsb_printf(S->b, "%zu", t->column);
}

static int tok_cb(const ams_token *t, void *user) {
  tok_json_state *S = (tok_json_state *)user;
  switch (t->type) {
    case AMS_TOK_START:
      tok_open(S, t);
      amsb_puts(S->b, ",\"name\":");
      amsb_json_str(S->b, t->name, t->name_len);
      amsb_printf(S->b, ",\"self_closing\":%s,\"attrs\":[",
                  t->self_closing ? "true" : "false");
      for (size_t k = 0; k < t->attr_count; ++k) {
        if (k > 0) {
          amsb_putc(S->b, ',');
        }
        amsb_putc(S->b, '{');
        amsb_json_str(S->b, "name", 4);
        amsb_putc(S->b, ':');
        amsb_json_str(S->b, t->attrs[k].name, strlen(t->attrs[k].name));
        amsb_puts(S->b, ",\"value\":");
        amsb_json_str(S->b, t->attrs[k].value, strlen(t->attrs[k].value));
        amsb_putc(S->b, '}');
      }
      amsb_puts(S->b, "]}");
      break;
    case AMS_TOK_END:
      tok_open(S, t);
      amsb_puts(S->b, ",\"name\":");
      amsb_json_str(S->b, t->name, t->name_len);
      amsb_putc(S->b, '}');
      break;
    case AMS_TOK_TEXT:
    case AMS_TOK_CDATA:
    case AMS_TOK_DECL:
    case AMS_TOK_COMMENT:
    case AMS_TOK_DOCTYPE:
      tok_open(S, t);
      amsb_puts(S->b, ",\"text\":");
      amsb_json_str(S->b, t->text, t->text_len);
      amsb_putc(S->b, '}');
      break;
    default:
      break;
  }
  return 0;
}

int ams_tokenize_string(const char *xml, size_t len, char **json_out,
                        char **err_out) {
  ams_buf *b;
  tok_json_state S;
  char *err = NULL;
  if (xml == NULL || json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  b = (ams_buf *)ams_alloc(sizeof(ams_buf));
  if (b == NULL) {
    return AMS_ERR_MEM;
  }
  if (amsb_init(b, len + 256) != AMS_OK) {
    ams_free(b);
    return AMS_ERR_MEM;
  }
  S.b = b;
  S.first = 1;
  S.failed = 0;
  amsb_putc(b, '[');
  int rc = ams_sax_walk(xml, len, tok_cb, &S, &err);
  amsb_putc(b, ']');
  if (rc != AMS_OK) {
    amsb_free(b);
    ams_free(b);
    if (err_out != NULL) {
      *err_out = err != NULL ? err : ams_strdup_c("tokenizer error");
    } else {
      ams_free(err);
    }
    return rc;
  }
  ams_free(err);
  *json_out = b->data;
  b->data = NULL;
  amsb_free(b);
  ams_free(b);
  return AMS_OK;
}
