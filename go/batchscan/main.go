// Command batchscan scans a directory tree of manifests and APKs in
// parallel by orchestrating the Python analyzer CLI.
//
//	batchscan [flags] <directory-or-file>...
//
// For each discovered artifact it runs
//
//	python3 python/manifest-analyzer <file> --format json
//
// with a bounded worker pool, aggregates the JSON reports and prints a
// table plus a JSON summary.  The tool is read-only: it never extracts,
// installs or runs an APK itself; extraction is done by the analyzer.
//
// Exit codes: 0 = no findings, 1 = findings, 2 = error.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"sort"
	"strings"
	"sync"
	"time"
)

const version = "1.0.0"

// Job is one artifact queued for scanning.
type Job struct {
	Path string
}

// Report mirrors the subset of the analyzer JSON document batchscan needs.
type Report struct {
	Target     string  `json:"target"`
	Package    *string `json:"package"`
	ExitCode   int     `json:"exit_code"`
	Findings   []struct {
		RuleID   string `json:"rule_id"`
		Severity string `json:"severity"`
		Subject  string `json:"subject"`
		Title    string `json:"title"`
	} `json:"findings"`
	Counts struct {
		Critical int `json:"Critical"`
		High     int `json:"High"`
		Medium   int `json:"Medium"`
		Low      int `json:"Low"`
		Info     int `json:"Info"`
	} `json:"counts"`
	DurationMS int    `json:"duration_ms"`
	Error      string `json:"-"` // set locally when the scan failed
}

// Result wraps a report with execution metadata.
type Result struct {
	Path     string
	Report   *Report
	Err      error
	Duration time.Duration
}

// Summary is the machine readable aggregate written with --json.
type Summary struct {
	Tool      string    `json:"tool"`
	Version   string    `json:"version"`
	ScannedAt time.Time `json:"scanned_at"`
	Roots     []string  `json:"roots"`
	Workers   int       `json:"workers"`
	Totals    struct {
		Files    int `json:"files"`
		Failed   int `json:"failed"`
		Findings int `json:"findings"`
		Critical int `json:"critical"`
		High     int `json:"high"`
		Medium   int `json:"medium"`
		Low      int `json:"low"`
		Info     int `json:"info"`
	} `json:"totals"`
	Results []ResultSummary `json:"results"`
}

// ResultSummary is the per-file entry in Summary.
type ResultSummary struct {
	Path     string `json:"path"`
	Package  string `json:"package,omitempty"`
	Findings int    `json:"findings"`
	Critical int    `json:"critical"`
	High     int    `json:"high"`
	Medium   int    `json:"medium"`
	Low      int    `json:"low"`
	Info     int    `json:"info"`
	Duration int64  `json:"duration_ms"`
	Error    string `json:"error,omitempty"`
}

// scanFunc runs one scan; replaceable in tests.
type scanFunc func(path string) (*Report, error)

// discover walks the roots and returns candidate manifest/APK files.
func discover(roots []string, followLinks bool) ([]string, error) {
	seen := make(map[string]bool)
	var files []string
	interesting := func(name string) bool {
		lower := strings.ToLower(name)
		switch {
		case lower == "androidmanifest.xml":
			return true
		case strings.HasSuffix(lower, "manifest.xml"):
			// apktool output (AndroidManifest.xml) and saved copies such as
			// vulnerable-manifest.xml / clean-manifest.xml
			return true
		case strings.HasSuffix(lower, ".apk"):
			return true
		case strings.HasSuffix(lower, ".aab"):
			return true
		case strings.HasSuffix(lower, ".xapk"):
			return true
		case strings.HasSuffix(lower, ".apks"):
			return true
		}
		return false
	}
	for _, root := range roots {
		info, err := os.Stat(root)
		if err != nil {
			return nil, fmt.Errorf("cannot stat %s: %w", root, err)
		}
		if !info.IsDir() {
			if !seen[root] {
				seen[root] = true
				files = append(files, root)
			}
			continue
		}
		err = filepath.Walk(root, func(path string, info os.FileInfo, err error) error {
			if err != nil {
				return err
			}
			if info.IsDir() {
				name := info.Name()
				if name == ".git" || name == "node_modules" || name == "build" {
					return filepath.SkipDir
				}
				return nil
			}
			if info.Mode()&os.ModeSymlink != 0 && !followLinks {
				return nil
			}
			if !info.Mode().IsRegular() && info.Mode()&os.ModeSymlink == 0 {
				return nil
			}
			if interesting(info.Name()) && !seen[path] {
				seen[path] = true
				files = append(files, path)
			}
			return nil
		})
		if err != nil {
			return nil, err
		}
	}
	sort.Strings(files)
	return files, nil
}

// runPythonScan invokes the analyzer CLI for one artifact.
func runPythonScan(python, analyzer string, timeout time.Duration) scanFunc {
	return func(path string) (*Report, error) {
		cmd := exec.Command(python, analyzer, path, "--format", "json", "--no-banner")
		cmd.Stderr = nil
		done := make(chan error, 1)
		var out []byte
		var err error
		go func() {
			out, err = cmd.Output()
			done <- err
		}()
		select {
		case err = <-done:
		case <-time.After(timeout):
			if cmd.Process != nil {
				_ = cmd.Process.Kill()
			}
			return nil, fmt.Errorf("scan timed out after %s", timeout)
		}
		var execErr *exec.ExitError
		if err != nil && !errors.As(err, &execErr) {
			return nil, err
		}
		// exit code 1 means "findings", which still prints a JSON document
		if len(out) == 0 {
			if execErr != nil {
				return nil, fmt.Errorf("analyzer exited %d: %s", execErr.ExitCode(), strings.TrimSpace(string(execErr.Stderr)))
			}
			return nil, errors.New("analyzer produced no output")
		}
		var report Report
		if err := json.Unmarshal(out, &report); err != nil {
			return nil, fmt.Errorf("invalid analyzer JSON: %w", err)
		}
		return &report, nil
	}
}

// scanAll runs jobs through a bounded worker pool, preserving input order.
func scanAll(jobs []Job, workers int, fn scanFunc) []Result {
	if workers < 1 {
		workers = 1
	}
	results := make([]Result, len(jobs))
	var wg sync.WaitGroup
	sem := make(chan struct{}, workers)
	for i, job := range jobs {
		wg.Add(1)
		go func(i int, job Job) {
			defer wg.Done()
			sem <- struct{}{}
			defer func() { <-sem }()
			start := time.Now()
			report, err := fn(job.Path)
			results[i] = Result{
				Path:     job.Path,
				Report:   report,
				Err:      err,
				Duration: time.Since(start),
			}
		}(i, job)
	}
	wg.Wait()
	return results
}

// aggregate builds the Summary document.
func aggregate(roots []string, workers int, results []Result) Summary {
	summary := Summary{
		Tool:      "manifest-sentinel-batchscan",
		Version:   version,
		ScannedAt: time.Now().UTC(),
		Roots:     roots,
		Workers:   workers,
	}
	for _, result := range results {
		entry := ResultSummary{Path: result.Path, Duration: result.Duration.Milliseconds()}
		summary.Totals.Files++
		if result.Err != nil {
			entry.Error = result.Err.Error()
			summary.Totals.Failed++
			summary.Results = append(summary.Results, entry)
			continue
		}
		report := result.Report
		if report.Package != nil {
			entry.Package = *report.Package
		}
		entry.Findings = len(report.Findings)
		entry.Critical = report.Counts.Critical
		entry.High = report.Counts.High
		entry.Medium = report.Counts.Medium
		entry.Low = report.Counts.Low
		entry.Info = report.Counts.Info
		summary.Totals.Findings += entry.Findings
		summary.Totals.Critical += entry.Critical
		summary.Totals.High += entry.High
		summary.Totals.Medium += entry.Medium
		summary.Totals.Low += entry.Low
		summary.Totals.Info += entry.Info
		summary.Results = append(summary.Results, entry)
	}
	return summary
}

func printTable(results []Result, w *os.File) {
	fmt.Fprintf(w, "%-48s %-8s %4s %4s %4s %4s %4s  %s\n",
		"TARGET", "PACKAGE", "CRIT", "HIGH", "MED", "LOW", "INFO", "STATUS")
	for _, result := range results {
		if result.Err != nil {
			fmt.Fprintf(w, "%-48s %-8s %4s %4s %4s %4s %4s  ERROR: %v\n",
				shorten(result.Path, 48), "-", "-", "-", "-", "-", "-", result.Err)
			continue
		}
		pkg := "-"
		if result.Report.Package != nil {
			pkg = shorten(*result.Report.Package, 8)
		}
		status := "clean"
		if len(result.Report.Findings) > 0 {
			status = fmt.Sprintf("%d finding(s)", len(result.Report.Findings))
		}
		fmt.Fprintf(w, "%-48s %-8s %4d %4d %4d %4d %4d  %s\n",
			shorten(result.Path, 48), pkg,
			result.Report.Counts.Critical, result.Report.Counts.High,
			result.Report.Counts.Medium, result.Report.Counts.Low,
			result.Report.Counts.Info, status)
	}
}

func shorten(s string, width int) string {
	if len(s) <= width {
		return s
	}
	if width <= 3 {
		return s[:width]
	}
	return "..." + s[len(s)-(width-3):]
}

func main() {
	var (
		jsonOut   = flag.Bool("json", false, "print the aggregate summary as JSON")
		workers   = flag.Int("workers", runtime.NumCPU(), "number of concurrent scans")
		python    = flag.String("python", "python3", "python interpreter")
		analyzer  = flag.String("analyzer", "", "path to python/manifest-analyzer")
		timeout   = flag.Duration("timeout", 120*time.Second, "per-file timeout")
		follow    = flag.Bool("follow-links", false, "follow symbolic links")
		showVer   = flag.Bool("version", false, "print the version")
		failEmpty = flag.Bool("fail-empty", false, "exit 2 when no artifacts were found")
	)
	flag.Usage = func() {
		fmt.Fprintf(flag.CommandLine.Output(),
			"usage: batchscan [flags] <dir> [<dir> ...]\n\n"+
				"Scans every AndroidManifest.xml, .apk, .aab, .xapk and .apks below the\n"+
				"given roots concurrently using the Python analyzer.\n\nflags:\n")
		flag.PrintDefaults()
	}
	flag.Parse()
	if *showVer {
		fmt.Printf("batchscan %s\n", version)
		return
	}
	if flag.NArg() == 0 {
		flag.Usage()
		os.Exit(2)
	}
	analyzerPath := *analyzer
	if analyzerPath == "" {
		analyzerPath = defaultAnalyzerPath()
	}
	if _, err := os.Stat(analyzerPath); err != nil {
		fmt.Fprintf(os.Stderr, "batchscan: analyzer not found at %s (use --analyzer)\n", analyzerPath)
		os.Exit(2)
	}
	roots := flag.Args()
	files, err := discover(roots, *follow)
	if err != nil {
		fmt.Fprintf(os.Stderr, "batchscan: %v\n", err)
		os.Exit(2)
	}
	if len(files) == 0 {
		fmt.Fprintln(os.Stderr, "batchscan: no manifests or APKs found")
		if *failEmpty {
			os.Exit(2)
		}
		return
	}
	jobs := make([]Job, len(files))
	for i, file := range files {
		jobs[i] = Job{Path: file}
	}
	maxWorkers := *workers
	if maxWorkers > len(jobs) {
		maxWorkers = len(jobs)
	}
	results := scanAll(jobs, maxWorkers, runPythonScan(*python, analyzerPath, *timeout))
	summary := aggregate(roots, maxWorkers, results)

	if *jsonOut {
		encoder := json.NewEncoder(os.Stdout)
		encoder.SetIndent("", "  ")
		if err := encoder.Encode(summary); err != nil {
			fmt.Fprintf(os.Stderr, "batchscan: %v\n", err)
			os.Exit(2)
		}
	} else {
		printTable(results, os.Stdout)
		fmt.Printf("\n%d file(s), %d finding(s): %d critical, %d high, %d medium, %d low, %d info, %d failed\n",
			summary.Totals.Files, summary.Totals.Findings, summary.Totals.Critical,
			summary.Totals.High, summary.Totals.Medium, summary.Totals.Low,
			summary.Totals.Info, summary.Totals.Failed)
	}
	if summary.Totals.Findings > 0 {
		os.Exit(1)
	}
	if summary.Totals.Failed > 0 {
		os.Exit(2)
	}
}

// defaultAnalyzerPath resolves python/manifest-analyzer relative to the
// executable (installed layout: <prefix>/bin/batchscan) or the CWD.
func defaultAnalyzerPath() string {
	candidates := []string{}
	if exe, err := os.Executable(); err == nil {
		dir := filepath.Dir(exe)
		candidates = append(candidates,
			filepath.Join(dir, "manifest-analyzer"),
			filepath.Join(dir, "..", "python", "manifest-analyzer"),
			filepath.Join(dir, "..", "..", "python", "manifest-analyzer"),
		)
	}
	candidates = append(candidates, filepath.Join("python", "manifest-analyzer"))
	for _, candidate := range candidates {
		if info, err := os.Stat(candidate); err == nil && !info.IsDir() {
			return candidate
		}
	}
	return candidates[len(candidates)-1]
}
