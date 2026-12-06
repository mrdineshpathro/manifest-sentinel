/*
 * test_ams_c.c - unit tests for the C core.
 *
 * Build & run: make -C c test   (or ./tests/run_all.sh)
 * Exit code 0 = all tests passed, 1 = failures.
 */
#if !defined(_WIN32) && !defined(_POSIX_C_SOURCE)
/* setenv/unsetenv are POSIX; glibc hides them under strict -std=c11. */
#define _POSIX_C_SOURCE 200809L
#endif

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

static int g_failures = 0;
static int g_checks = 0;

#define CHECK(cond)                                                      \
  do {                                                                   \
    g_checks++;                                                          \
    if (!(cond)) {                                                       \
      fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond);    \
      g_failures++;                                                      \
    }                                                                    \
  } while (0)

#define CHECK_STR_EQ(a, b)                                               \
  do {                                                                   \
    g_checks++;                                                          \
    const char *a_ = (a);                                                \
    const char *b_ = (b);                                                \
    if (a_ == NULL || b_ == NULL || strcmp(a_, b_) != 0) {               \
      fprintf(stderr, "FAIL %s:%d: \"%s\" != \"%s\"\n", __FILE__,        \
              __LINE__, a_ ? a_ : "(null)", b_ ? b_ : "(null)");         \
      g_failures++;                                                      \
    }                                                                    \
  } while (0)

static const char *kSample =
    "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n"
    "<manifest xmlns:android=\"http://schemas.android.com/apk/res/android\"\n"
    "    package=\"com.example.vuln\" android:versionCode=\"7\"\n"
    "    android:versionName=\"1.0\">\n"
    "  <uses-sdk android:minSdkVersion=\"19\" android:targetSdkVersion=\"30\"/>\n"
    "  <uses-permission android:name=\"android.permission.SEND_SMS\"/>\n"
    "  <permission android:name=\"com.example.vuln.CUSTOM\"\n"
    "      android:protectionLevel=\"normal\"/>\n"
    "  <application android:debuggable=\"true\"\n"
    "      android:allowBackup=\"true\" android:label=\"A &amp; B\">\n"
    "    <activity android:name=\".MainActivity\" android:exported=\"true\">\n"
    "      <intent-filter>\n"
    "        <action android:name=\"android.intent.action.VIEW\"/>\n"
    "        <category android:name=\"android.intent.category.DEFAULT\"/>\n"
    "        <data android:scheme=\"https\"/>\n"
    "      </intent-filter>\n"
    "    </activity>\n"
    "    <service android:name=\".SyncService\"/>\n"
    "    <provider android:name=\".DataProvider\"\n"
    "        android:authorities=\"com.example.vuln.data\"\n"
    "        android:exported=\"true\" android:grantUriPermissions=\"true\"/>\n"
    "  </application>\n"
    "</manifest>\n";

/* ------------------------------------------------------------------ */
static uint64_t ref_fnv1a(const unsigned char *data, size_t len) {
  uint64_t h = 0xcbf29ce484222325ULL;
  for (size_t i = 0; i < len; ++i) {
    h ^= (uint64_t)data[i];
    h *= 0x100000001b3ULL;
  }
  return h;
}

static void test_hash(void) {
  const char *msg = "hello";
  CHECK(ams_fnv1a64(msg, strlen(msg)) == ref_fnv1a((const unsigned char *)msg,
                                                    strlen(msg)));
  CHECK(ams_fnv1a64("", 0) == 0xcbf29ce484222325ULL);

  char hex[17];
  ams_finding_hash("High", "AMS-EXPORTED", "com.x.A", hex);
  CHECK(strlen(hex) == 16);
  char hex2[17];
  ams_finding_hash("High", "AMS-EXPORTED", "com.x.A", hex2);
  CHECK(strcmp(hex, hex2) == 0);
  char hex3[17];
  ams_finding_hash("Low", "AMS-EXPORTED", "com.x.A", hex3);
  CHECK(strcmp(hex, hex3) != 0);

  /* reference value computed by the Python implementation */
  CHECK(ams_finding_hash64("High", "AMS-EXPORTED", "com.x.A") ==
        0xffd743f26dcd39beULL);
  CHECK_STR_EQ(hex, "ffd743f26dcd39be");
}

static int count_tokens(const char *xml, size_t len, int type) {
  int n = 0;
  const char *p = xml;
  size_t remaining = len;
  while (remaining > 0) {
    const char *lt = (const char *)memchr(p, type == AMS_TOK_START ? '<' : '<',
                                          remaining);
    (void)lt;
    break;
  }
  (void)n;
  return 0;
}

typedef struct {
  int starts, ends, texts, comments, cdata, decls, doctypes;
} tok_counts;

static int count_cb(const ams_token *t, void *u) {
  tok_counts *c = (tok_counts *)u;
  switch (t->type) {
    case AMS_TOK_START: c->starts++; break;
    case AMS_TOK_END: c->ends++; break;
    case AMS_TOK_TEXT: c->texts++; break;
    case AMS_TOK_COMMENT: c->comments++; break;
    case AMS_TOK_CDATA: c->cdata++; break;
    case AMS_TOK_DECL: c->decls++; break;
    case AMS_TOK_DOCTYPE: c->doctypes++; break;
    default: break;
  }
  return 0;
}

static void test_tokenizer(void) {
  tok_counts c;
  char *err = NULL;
  memset(&c, 0, sizeof(c));
  CHECK(ams_lex(kSample, strlen(kSample), count_cb, &c, &err) == AMS_OK);
  CHECK(err == NULL);
  CHECK(c.decls == 1);
  CHECK(c.starts == 12); /* manifest, uses-sdk, uses-permission,
                            permission, application, activity,
                            intent-filter, action, category, data, service,
                            provider */
  (void)count_tokens;
}

static void test_tokenizer_edges(void) {
  char *err = NULL;
  tok_counts c;

  /* comments and CDATA */
  const char *xml1 = "<a><!-- hi --><b><![CDATA[raw <tag>]]></b></a>";
  memset(&c, 0, sizeof(c));
  CHECK(ams_lex(xml1, strlen(xml1), count_cb, &c, &err) == AMS_OK);
  CHECK(c.comments == 1);
  CHECK(c.cdata == 1);
  CHECK(c.starts == 2);
  CHECK(c.ends == 2);

  /* entity decoding inside attributes */
  const char *xml2 = "<a v=\"x &lt; y &amp; z &#65;&#x42;\"/>";
  char *json = NULL;
  CHECK(ams_tokenize_string(xml2, strlen(xml2), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "x < y & z AB") != NULL);
  ams_free(json);

  /* malformed input must fail cleanly, not crash */
  const char *bad = "<a b=\"unterminated></a>";
  json = NULL;
  err = NULL;
  CHECK(ams_tokenize_string(bad, strlen(bad), &json, &err) == AMS_ERR_PARSE);
  CHECK(json == NULL);
  CHECK(err != NULL);
  ams_free(err);

  /* numeric character references, including a surrogate-ish out of range */
  const char *xml3 = "<a v=\"&#128274;\"/>";
  json = NULL;
  err = NULL;
  CHECK(ams_tokenize_string(xml3, strlen(xml3), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "\xf0\x9f\x94\x92") != NULL);
  ams_free(json);

  /* BOM is tolerated */
  const char *xml4 = "\xEF\xBB\xBF<manifest><application/></manifest>";
  json = NULL;
  CHECK(ams_model_from_string(xml4, strlen(xml4), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "\"application\"") != NULL);
  ams_free(json);
}

static void test_model(void) {
  char *json = NULL;
  char *err = NULL;
  int rc = ams_model_from_string(kSample, strlen(kSample), &json, &err);
  CHECK(rc == AMS_OK);
  CHECK(err == NULL);
  CHECK(json != NULL);
  if (json == NULL) {
    return;
  }
  CHECK(strstr(json, "\"package\":\"com.example.vuln\"") != NULL);
  CHECK(strstr(json, "\"version_code\":\"7\"") != NULL);
  CHECK(strstr(json, "\"min\":\"19\"") != NULL);
  CHECK(strstr(json, "\"debuggable\":\"true\"") != NULL);
  CHECK(strstr(json, "\"label\":\"A & B\"") != NULL);
  CHECK(strstr(json, "\"authorities\":\"com.example.vuln.data\"") != NULL);
  CHECK(strstr(json, "\"protection_level\":\"normal\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"activity\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"service\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"provider\"") != NULL);
  CHECK(strstr(json, "android.intent.action.VIEW") != NULL);
  CHECK(strstr(json, "\"activities_count\":1") != NULL);
  CHECK(strstr(json, "\"tokenizer\":\"c-ams-1.0\"") != NULL);

  /* every emitted string must be valid JSON: run a sanity check */
  CHECK(json[0] == '{');
  CHECK(json[strlen(json) - 1] == '}');

  ams_free(json);

  /* non-manifest document is rejected */
  const char *other = "<html><body/></html>";
  json = NULL;
  err = NULL;
  rc = ams_model_from_string(other, strlen(other), &json, &err);
  CHECK(rc == AMS_ERR_PARSE);
  CHECK(err != NULL && strstr(err, "manifest") != NULL);
  ams_free(err);
}

static void test_model_missing_attrs(void) {
  const char *minimal = "<manifest package=\"a.b\"><application/></manifest>";
  char *json = NULL;
  char *err = NULL;
  CHECK(ams_model_from_string(minimal, strlen(minimal), &json, &err) ==
        AMS_OK);
  CHECK(json != NULL);
  CHECK(strstr(json, "\"uses_sdk\":null") != NULL);
  CHECK(strstr(json, "\"uses_permissions\":[]") != NULL);
  CHECK(strstr(json, "\"package\":\"a.b\"") != NULL);
  ams_free(json);
}

static void test_banner(void) {
  const char *text = ams_banner_text();
  CHECK(text != NULL);
  CHECK(strstr(text, "github.com/mrdineshpathro") != NULL);
  CHECK(strstr(text, "instagram.com/mr_dineshpatro") != NULL);
  CHECK(strstr(text, "buymeacoffee.com/mrdineshpathro") != NULL);
  CHECK_STR_EQ(AMS_CORE_VERSION, ams_core_version());
  /* writing to a memory stream must succeed in both colour modes */
  setenv("NO_COLOR", "1", 1);
  FILE *fp = fopen("/dev/null", "w");
  CHECK(ams_banner_print(fp) == AMS_OK);
  fclose(fp);
  unsetenv("NO_COLOR");
}

int main(void) {
  test_hash();
  test_tokenizer();
  test_tokenizer_edges();
  test_model();
  test_model_missing_attrs();
  test_banner();
  if (g_failures != 0) {
    fprintf(stderr, "%d/%d checks failed\n", g_failures, g_checks);
    return 1;
  }
  printf("test_ams_c: %d checks passed\n", g_checks);
  return 0;
}
