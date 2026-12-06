/*
 * ams_core.h - Android Manifest Analyzer C core.
 *
 * The C layer is deliberately dependency-free.  It provides:
 *   - a streaming XML tokenizer (fast, allocation-light, no libxml2),
 *   - an AndroidManifest model builder on top of that tokenizer,
 *   - a FNV-1a 64 bit hash implemented in x86-64 NASM (c/fnv1a.asm),
 *   - the terminal banner shared by every entry point.
 *
 * The shared library is loaded from Python through ctypes.  All returned
 * strings are heap allocated and must be released with ams_free().  On any
 * error the out-parameters are set (json may be NULL, err is a malloc'ed
 * human readable message) and a non-zero status is returned.
 */
#ifndef AMS_CORE_H
#define AMS_CORE_H

#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

#ifdef __cplusplus
extern "C" {
#endif

#if !defined(_POSIX_C_SOURCE) && !defined(__cplusplus)
#define _POSIX_C_SOURCE 200809L
#endif

#define AMS_CORE_VERSION "1.0.0"
#define AMS_CORE_API 1

typedef enum {
  AMS_OK = 0,
  AMS_ERR_IO = 1,
  AMS_ERR_PARSE = 2,
  AMS_ERR_MEM = 3,
  AMS_ERR_ARG = 4
} ams_status;

/* Token kinds produced by the XML lexer. */
typedef enum {
  AMS_TOK_DECL = 1,   /* <?xml ... ?>                       */
  AMS_TOK_COMMENT,    /* <!-- ... -->                       */
  AMS_TOK_DOCTYPE,    /* <!DOCTYPE ...>                     */
  AMS_TOK_START,      /* <name a="b">  or  <name a="b"/>    */
  AMS_TOK_END,        /* </name>                            */
  AMS_TOK_TEXT,       /* character data outside CDATA       */
  AMS_TOK_CDATA,      /* <![CDATA[ ... ]]>                  */
  AMS_TOK_EOF
} ams_token_type;

typedef struct {
  const char *name;   /* attribute name, namespace prefix preserved */
  const char *value;  /* decoded attribute value (UTF-8)            */
} ams_attr;

typedef struct {
  ams_token_type type;
  const char *name;      /* element name for START/END, NULL otherwise */
  size_t name_len;
  int self_closing;      /* only meaningful for AMS_TOK_START          */
  const ams_attr *attrs; /* only meaningful for AMS_TOK_START          */
  size_t attr_count;
  const char *text;      /* decoded character data for TEXT/CDATA/DECL */
  size_t text_len;
  size_t line;
  size_t column;
} ams_token;

typedef int (*ams_token_cb)(const ams_token *tok, void *user);

/* ------------------------------------------------------------------ */
/* Memory helpers                                                       */
/* ------------------------------------------------------------------ */
void *ams_alloc(size_t n);
void *ams_realloc(void *p, size_t n);
void ams_free(void *p);
void ams_zero(void *p, size_t n);

/* ------------------------------------------------------------------ */
/* Version / banner                                                     */
/* ------------------------------------------------------------------ */
const char *ams_core_version(void);
const char *ams_banner_text(void);          /* static, plain text      */
int ams_banner_print(FILE *fp);             /* honours NO_COLOR/isatty */

/* ------------------------------------------------------------------ */
/* Tokenizer                                                            */
/* ------------------------------------------------------------------ */
/* Streams every token through cb.  Returns AMS_OK or AMS_ERR_PARSE.     */
int ams_lex(const char *xml, size_t len, ams_token_cb cb, void *user,
            char **err_out);

/* Convenience: tokenize into a JSON array of token objects.            */
int ams_tokenize_string(const char *xml, size_t len, char **json_out,
                        char **err_out);

/* ------------------------------------------------------------------ */
/* Manifest model                                                       */
/* ------------------------------------------------------------------ */
/* Parses an AndroidManifest.xml into a normalized JSON model.          */
int ams_model_from_file(const char *path, char **json_out, char **err_out);
int ams_model_from_string(const char *xml, size_t len, char **json_out,
                          char **err_out);

/* ------------------------------------------------------------------ */
/* Hashing (asm implementation)                                         */
/* ------------------------------------------------------------------ */
uint64_t ams_fnv1a64(const void *data, size_t len);
/* Stable identity of a finding: fnv1a(severity \\x1f rule \\x1f subject) */
uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
                            const char *subject);
/* Same value rendered as 16 lowercase hex chars.                        */
void ams_finding_hash(const char *severity, const char *rule_id,
                      const char *subject, char out_hex[17]);

#ifdef __cplusplus
}
#endif

#endif /* AMS_CORE_H */
