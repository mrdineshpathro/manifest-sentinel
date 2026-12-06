/*
 * ams_internal.h - private helpers shared by the C translation units.
 */
#ifndef AMS_INTERNAL_H
#define AMS_INTERNAL_H

#include <stddef.h>

#include "ams_core.h"

typedef struct {
  char *data;
  size_t len;
  size_t cap;
} ams_buf;

int amsb_init(ams_buf *b, size_t hint);
void amsb_free(ams_buf *b);
int amsb_append(ams_buf *b, const char *s, size_t n);
int amsb_puts(ams_buf *b, const char *s);
int amsb_putc(ams_buf *b, char c);
int amsb_printf(ams_buf *b, const char *fmt, ...);
int amsb_json_str(ams_buf *b, const char *s, size_t n);

typedef struct {
  const char *name;
  size_t name_len;
  int self_closing;
  ams_attr *attrs;
  size_t attr_count;
  size_t attr_cap;
  const char *body_start;
  size_t body_len;
  size_t line;
  size_t column;
} ams_elem;

typedef enum {
  AMS_NODE_ELEMENT = 1,
  AMS_NODE_TEXT
} ams_node_kind;

typedef struct ams_node {
  ams_node_kind kind;
  char *name;          /* decoded element name (elements only)           */
  ams_attr *attrs;     /* decoded attributes (elements only)             */
  size_t attr_count;
  char *text;          /* decoded text content (text nodes only)         */
  size_t text_len;
  struct ams_node **children;
  size_t child_count;
  size_t child_cap;
  int self_closing;
  size_t line;
  size_t column;
} ams_node;

typedef struct {
  ams_node *root;
  char *doctype_present; /* "1" when a DOCTYPE token was seen */
} ams_doc;

void ams_node_free(ams_node *n);
void ams_doc_free(ams_doc *doc);
char *ams_strndup(const char *s, size_t n);
char *ams_strdup_c(const char *s);
const char *ams_attr_get(const ams_node *n, const char *name);
const char *ams_attr_get_suffixed(const ams_node *n, const char *local);
int ams_parse_xml(const char *xml, size_t len, ams_doc *out, char **err);
int ams_decode_entities(const char *in, size_t n, char **out, size_t *out_n);
int ams_sax_walk(const char *xml, size_t len, ams_token_cb cb, void *user,
                 char **err);

#endif /* AMS_INTERNAL_H */
