package main

import (
	"encoding/json"
	"errors"
	"io/ioutil"
	"os"
	"path/filepath"
	"sync/atomic"
	"testing"
	"time"
)

var tempDirs []string

// cleanTempDirs removes every directory created by tempDir.
func cleanTempDirs() {
	for _, dir := range tempDirs {
		_ = os.RemoveAll(dir)
	}
}

// tempDir is a small replacement for t.TempDir (keeps the suite runnable on
// older toolchains while the code targets modern Go).
func tempDir(t *testing.T) string {
	t.Helper()
	dir, err := ioutil.TempDir("", "batchscan-test-")
	if err != nil {
		t.Fatal(err)
	}
	// Registered for cleanup at process exit; tests are short lived.
	tempDirs = append(tempDirs, dir)
	return dir
}

func writeFile(t *testing.T, dir, name, content string) string {
	t.Helper()
	path := filepath.Join(dir, name)
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		t.Fatal(err)
	}
	if err := ioutil.WriteFile(path, []byte(content), 0o644); err != nil {
		t.Fatal(err)
	}
	return path
}

func TestDiscoverFindsManifestsAndApks(t *testing.T) {
	dir := tempDir(t)
	writeFile(t, dir, "a/AndroidManifest.xml", "<manifest/>")
	writeFile(t, dir, "b/c/app.apk", "PK")
	writeFile(t, dir, "bundle.xapk", "PK")
	writeFile(t, dir, "notes.txt", "ignore me")
	writeFile(t, dir, "saved/clean-manifest.xml", "<manifest/>")
	writeFile(t, dir, "node_modules/x/AndroidManifest.xml", "<manifest/>")

	files, err := discover([]string{dir}, false)
	if err != nil {
		t.Fatalf("discover: %v", err)
	}
	if len(files) != 4 {
		t.Fatalf("expected 4 artifacts, got %d: %v", len(files), files)
	}
	for _, file := range files {
		if filepath.Base(file) == "notes.txt" {
			t.Fatalf("notes.txt should be ignored")
		}
		if filepath.Base(filepath.Dir(file)) == "node_modules" {
			t.Fatalf("node_modules should be skipped")
		}
	}
}

func TestDiscoverAcceptsSingleFile(t *testing.T) {
	dir := tempDir(t)
	path := writeFile(t, dir, "AndroidManifest.xml", "<manifest/>")
	files, err := discover([]string{path}, false)
	if err != nil || len(files) != 1 || files[0] != path {
		t.Fatalf("unexpected result: %v %v", files, err)
	}
}

func TestDiscoverMissingRoot(t *testing.T) {
	if _, err := discover([]string{filepath.Join(tempDir(t), "nope")}, false); err == nil {
		t.Fatal("expected an error for a missing root")
	}
}

func TestScanAllRunsConcurrentlyAndKeepsOrder(t *testing.T) {
	jobs := []Job{{Path: "1"}, {Path: "2"}, {Path: "3"}, {Path: "4"}, {Path: "5"}}
	var active int32
	var maxActive int32
	fn := func(path string) (*Report, error) {
		current := atomic.AddInt32(&active, 1)
		for {
			old := atomic.LoadInt32(&maxActive)
			if current <= old || atomic.CompareAndSwapInt32(&maxActive, old, current) {
				break
			}
		}
		time.Sleep(20 * time.Millisecond)
		atomic.AddInt32(&active, -1)
		return &Report{Target: path, ExitCode: 0}, nil
	}
	results := scanAll(jobs, 3, fn)
	if len(results) != 5 {
		t.Fatalf("expected 5 results, got %d", len(results))
	}
	for i, result := range results {
		if result.Path != jobs[i].Path {
			t.Fatalf("order lost: result %d is %s", i, result.Path)
		}
	}
	if maxActive < 2 {
		t.Fatalf("expected concurrent execution, max active %d", maxActive)
	}
	if maxActive > 3 {
		t.Fatalf("worker limit exceeded: %d", maxActive)
	}
}

func TestAggregateCountsFindingsAndErrors(t *testing.T) {
	first := &Report{}
	first.Package = strPtr("com.example.a")
	first.Findings = make([]struct {
		RuleID   string `json:"rule_id"`
		Severity string `json:"severity"`
		Subject  string `json:"subject"`
		Title    string `json:"title"`
	}, 2)
	first.Counts.Critical = 1
	first.Counts.High = 1
	results := []Result{
		{Path: "a.xml", Report: first, Duration: 5 * time.Millisecond},
		{Path: "b.xml", Err: errors.New("boom"), Duration: 2 * time.Millisecond},
	}
	summary := aggregate([]string{"."}, 2, results)
	if summary.Totals.Files != 2 || summary.Totals.Failed != 1 {
		t.Fatalf("totals wrong: %+v", summary.Totals)
	}
	if summary.Totals.Findings != 2 || summary.Totals.Critical != 1 || summary.Totals.High != 1 {
		t.Fatalf("finding totals wrong: %+v", summary.Totals)
	}
	if summary.Results[0].Package != "com.example.a" {
		t.Fatalf("package not copied: %+v", summary.Results[0])
	}
	if summary.Results[1].Error == "" {
		t.Fatalf("error not recorded: %+v", summary.Results[1])
	}
	payload, err := json.Marshal(summary)
	if err != nil {
		t.Fatalf("summary must marshal: %v", err)
	}
	if len(payload) < 50 {
		t.Fatalf("suspiciously small summary: %s", payload)
	}
}

func TestRunPythonScanParsesAnalyzerOutput(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", `import json, sys
print(json.dumps({
  "target": sys.argv[1],
  "package": "com.example.fake",
  "exit_code": 1,
  "findings": [{"rule_id": "AMS-DEBUGGABLE", "severity": "Critical",
                "subject": "application", "title": "debuggable"}],
  "counts": {"Critical": 1, "High": 0, "Medium": 0, "Low": 0, "Info": 0}
}))
sys.exit(1)
`)
	scan := runPythonScan("python3", fake, 10*time.Second)
	report, err := scan("thing.apk")
	if err != nil {
		t.Fatalf("scan: %v", err)
	}
	if report.Package == nil || *report.Package != "com.example.fake" {
		t.Fatalf("package not parsed: %+v", report.Package)
	}
	if len(report.Findings) != 1 || report.Counts.Critical != 1 {
		t.Fatalf("findings not parsed: %+v", report)
	}
}

func TestRunPythonScanReportsGarbage(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", "print('not json')\n")
	scan := runPythonScan("python3", fake, 5*time.Second)
	if _, err := scan("thing.apk"); err == nil {
		t.Fatal("expected an error for invalid JSON")
	}
}

func TestRunPythonScanHandlesNonZeroWithoutOutput(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", "import sys; sys.exit(2)\n")
	scan := runPythonScan("python3", fake, 5*time.Second)
	if _, err := scan("thing.apk"); err == nil {
		t.Fatal("expected an error for a silent failure")
	}
}

func TestMain(m *testing.M) {
	code := m.Run()
	cleanTempDirs()
	os.Exit(code)
}

func TestShorten(t *testing.T) {
	if got := shorten("abc", 5); got != "abc" {
		t.Fatalf("shorten: %s", got)
	}
	if got := shorten("abcdefghij", 7); got != "...ghij" {
		t.Fatalf("shorten: %s", got)
	}
}

func strPtr(s string) *string { return &s }
