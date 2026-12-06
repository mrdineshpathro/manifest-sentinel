/*
 * ams_mem.c - allocation helpers shared by the whole C core.
 */
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

void *ams_alloc(size_t n) {
  if (n == 0) {
    n = 1;
  }
  return malloc(n);
}

void *ams_realloc(void *p, size_t n) {
  if (n == 0) {
    n = 1;
  }
  return realloc(p, n);
}

void ams_free(void *p) { free(p); }

void ams_zero(void *p, size_t n) { memset(p, 0, n); }
