/*
 * ams_banner.c - the terminal banner shared by the C entry points.
 *
 * This is a byte-for-byte port of python/manifest_analyzer/banner.py::
 * render_banner().  Keep the two in sync when editing; the test suite
 * (tests/test_banner_consistency.py) diffs their plain output.
 *
 * Colours are emitted only when the stream is a TTY (or AMS_FORCE_COLOR=1)
 * and NO_COLOR is not set.
 */
#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

#if defined(_WIN32)
#define AMS_ISATTY _isatty
#include <io.h>
#else
#include <unistd.h>
#define AMS_ISATTY isatty
#endif

#define C_RESET "\033[0m"
#define C_BOLD "\033[1m"
#define C_DIM "\033[2m"
#define C_NEON "\033[38;5;48m"
#define C_CYAN "\033[38;5;81m"
#define C_YELLOW "\033[38;5;221m"
#define C_GREY "\033[38;5;240m"

#define INNER 60

static int colours_enabled(FILE *fp) {
  const char *no_color = getenv("NO_COLOR");
  if (no_color != NULL) {
    return 0;
  }
  if (getenv("AMS_FORCE_COLOR") != NULL) {
    return 1;
  }
  return AMS_ISATTY(fileno(fp));
}

typedef struct {
  char data[4096];
  size_t used;
} outbuf;

static void out_puts(outbuf *o, const char *s) {
  size_t n = strlen(s);
  if (o->used + n >= sizeof(o->data)) {
    return;
  }
  memcpy(o->data + o->used, s, n);
  o->used += n;
  o->data[o->used] = '\0';
}

static void out_col(outbuf *o, int on, const char *colour, const char *s) {
  if (on) {
    out_puts(o, colour);
    out_puts(o, s);
    out_puts(o, C_RESET);
  } else {
    out_puts(o, s);
  }
}

/* Build "|" + " " + text + padding to INNER + "|" */
static void box_row(char *dst, size_t cap, const char *text) {
  size_t n = strlen(text);
  if (n > (size_t)INNER - 2) {
    n = (size_t)INNER - 2;
  }
  size_t o = 0;
  if (cap < (size_t)INNER + 3) {
    if (cap > 0) {
      dst[0] = '\0';
    }
    return;
  }
  dst[o++] = '|';
  dst[o++] = ' ';
  memcpy(dst + o, text, n);
  o += n;
  /* "|" + " " + text + pad + "|" is INNER + 2 characters; stop one column
     short of that so the closing '|' lines up with rule_row(). */
  while (o < (size_t)INNER + 1) {
    dst[o++] = ' ';
  }
  dst[o++] = '|';
  dst[o] = '\0';
}

static void rule_row(char *dst, size_t cap) {
  size_t o = 0;
  if (cap < (size_t)INNER + 3) {
    if (cap > 0) {
      dst[0] = '\0';
    }
    return;
  }
  dst[o++] = '+';
  memset(dst + o, '=', (size_t)INNER);
  o += (size_t)INNER;
  dst[o++] = '+';
  dst[o] = '\0';
}

int ams_banner_print(FILE *fp) {
  outbuf o;
  char row[512];
  char line[1024];
  char title[256];
  char ver[32];
  char pad[128];
  int colour;
  int i;
  int title_pad;

  static const char *const kLabels[3] = {"GitHub", "Instagram",
                                        "Buy Me a Coffee"};
  static const char *const kUrls[3] = {"https://github.com/mrdineshpathro",
                                      "https://www.instagram.com/mr_dineshpatro",
                                      "https://buymeacoffee.com/mrdineshpathro"};

  if (fp == NULL) {
    fp = stdout;
  }
  colour = colours_enabled(fp);
  o.used = 0;
  o.data[0] = '\0';

  snprintf(title, sizeof(title), "[o_o]  ANDROID MANIFEST ANALYZER");
  snprintf(ver, sizeof(ver), "v%s", AMS_CORE_VERSION);
  /* Row layout: "|" + " " + title + pad + ver + " " + "|" == INNER + 2 chars,
     the same width as rule_row() and box_row(). */
  title_pad = INNER - (int)strlen(title) - (int)strlen(ver) - 2;
  if (title_pad < 1) {
    title_pad = 1;
  }
  memset(pad, ' ', (size_t)title_pad);
  pad[title_pad] = '\0';

  out_puts(&o, "\n  ");
  rule_row(row, sizeof(row));
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n  | ");
  out_col(&o, colour, C_BOLD C_NEON, title);
  out_puts(&o, pad);
  out_col(&o, colour, C_GREY, ver);
  out_puts(&o, " |\n");

  out_puts(&o, "  ");
  box_row(row, sizeof(row), "inspect / detect / secure");
  out_col(&o, colour, C_CYAN, row);
  out_puts(&o, "\n  ");
  box_row(row, sizeof(row), "<manifest/>  xml / nasm hash / json rules");
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n  ");
  rule_row(row, sizeof(row));
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n\n");

  for (i = 0; i < 3; ++i) {
    snprintf(line, sizeof(line), "  %-16s", kLabels[i]);
    out_col(&o, colour, C_DIM, line);
    snprintf(line, sizeof(line), "  %s\n", kUrls[i]);
    out_puts(&o, line);
  }
  out_puts(&o, "  ");
  out_col(&o, colour, C_YELLOW,
          "tip: --no-banner hides this box, --about prints the links only");
  out_puts(&o, "\n\n");

  fputs(o.data, fp);
  fflush(fp);
  return AMS_OK;
}

const char *ams_core_version(void) { return AMS_CORE_VERSION; }

const char *ams_banner_text(void) {
  static char buf[1024];
  snprintf(buf, sizeof(buf),
           "Android Manifest Analyzer v%s\n"
           "  inspect | detect | secure\n"
           "  GitHub:          https://github.com/mrdineshpathro\n"
           "  Instagram:       https://www.instagram.com/mr_dineshpatro\n"
           "  Buy Me a Coffee: https://buymeacoffee.com/mrdineshpathro",
           AMS_CORE_VERSION);
  return buf;
}
