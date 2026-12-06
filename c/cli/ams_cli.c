/*
 * ams_cli.c - small command line front end for the C core.
 *
 * Used by the shell wrapper (run.sh --banner) and by the C test suite so the
 * tokenizer/model/hash primitives can be exercised without Python.
 *
 *   ams_c banner                 print the coloured banner
 *   ams_c banner-plain           print the banner without ANSI codes
 *   ams_c about                  print links only
 *   ams_c version                print the core version
 *   ams_c hash <sev> <rule> <sub> print the 16 hex finding hash
 *   ams_c model <file>           print the normalized manifest model (JSON)
 *   ams_c tokenize <file>        print every XML token as JSON
 */
#define _POSIX_C_SOURCE 200809L

#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#include "ams_core.h"

static int read_file(const char *path, char **out, size_t *out_len) {
  FILE *fp = fopen(path, "rb");
  long size;
  char *buf;
  size_t got;
  if (fp == NULL) {
    fprintf(stderr, "ams_c: cannot open %s\n", path);
    return 1;
  }
  fseek(fp, 0, SEEK_END);
  size = ftell(fp);
  fseek(fp, 0, SEEK_SET);
  if (size < 0 || (unsigned long)size > 64u * 1024u * 1024u) {
    fclose(fp);
    fprintf(stderr, "ams_c: file too large or unreadable\n");
    return 1;
  }
  buf = (char *)ams_alloc((size_t)size + 1);
  if (buf == NULL) {
    fclose(fp);
    return 1;
  }
  got = fread(buf, 1, (size_t)size, fp);
  fclose(fp);
  buf[got] = '\0';
  *out = buf;
  *out_len = got;
  return 0;
}

static int usage(void) {
  fputs("usage: ams_c <banner|banner-plain|about|version|hash|model|tokenize>\n",
        stderr);
  return 2;
}

int main(int argc, char **argv) {
  if (argc < 2) {
    return usage();
  }
  if (strcmp(argv[1], "banner") == 0) {
    return ams_banner_print(stdout) == AMS_OK ? 0 : 2;
  }
  if (strcmp(argv[1], "banner-plain") == 0) {
    unsetenv("AMS_FORCE_COLOR");
    setenv("NO_COLOR", "1", 1);
    return ams_banner_print(stdout) == AMS_OK ? 0 : 2;
  }
  if (strcmp(argv[1], "about") == 0) {
    puts("Android Manifest Analyzer " AMS_CORE_VERSION);
    puts("GitHub:          https://github.com/mrdineshpathro");
    puts("Instagram:       https://www.instagram.com/mr_dineshpatro");
    puts("Buy Me a Coffee: https://buymeacoffee.com/mrdineshpathro");
    return 0;
  }
  if (strcmp(argv[1], "version") == 0) {
    puts(AMS_CORE_VERSION);
    return 0;
  }
  if (strcmp(argv[1], "hash") == 0) {
    char hex[17];
    if (argc < 5) {
      return usage();
    }
    ams_finding_hash(argv[2], argv[3], argv[4], hex);
    puts(hex);
    return 0;
  }
  if (strcmp(argv[1], "model") == 0) {
    char *json = NULL, *err = NULL;
    int rc;
    if (argc < 3) {
      return usage();
    }
    rc = ams_model_from_file(argv[2], &json, &err);
    if (rc != AMS_OK) {
      fprintf(stderr, "ams_c: %s\n", err != NULL ? err : "error");
      ams_free(err);
      return 2;
    }
    puts(json);
    ams_free(json);
    return 0;
  }
  if (strcmp(argv[1], "tokenize") == 0) {
    char *xml = NULL, *json = NULL, *err = NULL;
    size_t len = 0;
    int rc;
    if (argc < 3) {
      return usage();
    }
    if (read_file(argv[2], &xml, &len) != 0) {
      return 2;
    }
    rc = ams_tokenize_string(xml, len, &json, &err);
    ams_free(xml);
    if (rc != AMS_OK) {
      fprintf(stderr, "ams_c: %s\n", err != NULL ? err : "error");
      ams_free(err);
      return 2;
    }
    puts(json);
    ams_free(json);
    return 0;
  }
  return usage();
}
