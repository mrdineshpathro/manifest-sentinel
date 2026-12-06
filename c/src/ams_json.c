/*
 * ams_json.c - tiny string builder used to serialise the manifest model.
 */
#include <stdarg.h>
#include <stdio.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

int amsb_init(ams_buf *b, size_t hint) {
  if (hint < 64) {
    hint = 64;
  }
  b->data = (char *)ams_alloc(hint);
  if (b->data == NULL) {
    b->len = b->cap = 0;
    return AMS_ERR_MEM;
  }
  b->len = 0;
  b->cap = hint;
  b->data[0] = '\0';
  return AMS_OK;
}

void amsb_free(ams_buf *b) {
  if (b->data != NULL) {
    ams_free(b->data);
  }
  b->data = NULL;
  b->len = b->cap = 0;
}

static int amsb_reserve(ams_buf *b, size_t extra) {
  if (b->len + extra + 1 <= b->cap) {
    return AMS_OK;
  }
  size_t want = b->cap * 2;
  while (want < b->len + extra + 1) {
    want *= 2;
  }
  char *p = (char *)ams_realloc(b->data, want);
  if (p == NULL) {
    return AMS_ERR_MEM;
  }
  b->data = p;
  b->cap = want;
  return AMS_OK;
}

int amsb_append(ams_buf *b, const char *s, size_t n) {
  if (amsb_reserve(b, n) != AMS_OK) {
    return AMS_ERR_MEM;
  }
  memcpy(b->data + b->len, s, n);
  b->len += n;
  b->data[b->len] = '\0';
  return AMS_OK;
}

int amsb_puts(ams_buf *b, const char *s) { return amsb_append(b, s, strlen(s)); }

int amsb_putc(ams_buf *b, char c) { return amsb_append(b, &c, 1); }

int amsb_printf(ams_buf *b, const char *fmt, ...) {
  char tmp[512];
  va_list ap;
  int n;
  va_start(ap, fmt);
  n = vsnprintf(tmp, sizeof(tmp), fmt, ap);
  va_end(ap);
  if (n < 0) {
    return AMS_ERR_ARG;
  }
  if ((size_t)n >= sizeof(tmp)) {
    /* rare long piece: allocate */
    char *big = (char *)ams_alloc((size_t)n + 1);
    if (big == NULL) {
      return AMS_ERR_MEM;
    }
    va_start(ap, fmt);
    vsnprintf(big, (size_t)n + 1, fmt, ap);
    va_end(ap);
    int rc = amsb_append(b, big, (size_t)n);
    ams_free(big);
    return rc;
  }
  return amsb_append(b, tmp, (size_t)n);
}

/* JSON string escaping: ", \, control chars, and invalid UTF-8 bytes get
 * replaced with U+FFFD so the output is always valid JSON. */
int amsb_json_str(ams_buf *b, const char *s, size_t n) {
  size_t i = 0;
  if (amsb_putc(b, '"') != AMS_OK) {
    return AMS_ERR_MEM;
  }
  while (i < n) {
    unsigned char c = (unsigned char)s[i];
    if (c == '"' || c == '\\') {
      if (amsb_putc(b, '\\') != AMS_OK || amsb_putc(b, (char)c) != AMS_OK) {
        return AMS_ERR_MEM;
      }
      i++;
    } else if (c == '\n') {
      amsb_puts(b, "\\n");
      i++;
    } else if (c == '\r') {
      amsb_puts(b, "\\r");
      i++;
    } else if (c == '\t') {
      amsb_puts(b, "\\t");
      i++;
    } else if (c < 0x20) {
      amsb_printf(b, "\\u%04x", c);
      i++;
    } else if (c < 0x80) {
      amsb_putc(b, (char)c);
      i++;
    } else {
      /* Validate the sequence length; pass through valid UTF-8. */
      size_t need = 0;
      if ((c & 0xE0) == 0xC0) {
        need = 1;
      } else if ((c & 0xF0) == 0xE0) {
        need = 2;
      } else if ((c & 0xF8) == 0xF0) {
        need = 3;
      }
      int ok = need > 0 && i + need < n;
      if (ok) {
        for (size_t k = 1; k <= need; ++k) {
          if (((unsigned char)s[i + k] & 0xC0) != 0x80) {
            ok = 0;
            break;
          }
        }
      }
      if (ok) {
        amsb_append(b, s + i, need + 1);
        i += need + 1;
      } else {
        amsb_puts(b, "\\ufffd");
        i++;
      }
    }
  }
  return amsb_putc(b, '"');
}
