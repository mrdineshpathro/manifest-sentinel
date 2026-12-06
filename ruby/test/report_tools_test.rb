# frozen_string_literal: true

# Unit tests for ReportTools (minitest, stdlib only).
$LOAD_PATH.unshift(File.expand_path('../lib', __dir__))
require 'minitest/autorun'
require 'report_tools'
require 'json'
require 'tmpdir'

# The WASI shim exposes no writable host filesystem; file-writing tests are
# skipped there and run natively on Kali.
AMS_WASI = !defined?(AMS_SHIM).nil?

class ReportToolsTest < Minitest::Test
  SAMPLE = {
    'tool' => 'android-manifest-analyzer',
    'version' => '1.0.0',
    'target' => 'samples/vulnerable-manifest.xml',
    'package' => 'com.example.vuln',
    'version_name' => '1.0',
    'finished_at' => '2026-12-06T00:00:00+00:00',
    'findings' => [
      {
        'rule_id' => 'AMS-DEBUGGABLE',
        'title' => 'Application is debuggable',
        'severity' => 'Critical',
        'subject' => 'application',
        'evidence' => 'android:debuggable="true"',
        'description' => 'desc',
        'recommendation' => 'fix it',
        'cwe' => 'CWE-489',
        'reference' => 'https://example.com',
        'hash' => 'aaaaaaaabbbbbbbb'
      },
      {
        'rule_id' => 'AMS-ALLOW-BACKUP',
        'title' => 'Application data can be backed up',
        'severity' => 'Medium',
        'subject' => 'application',
        'evidence' => 'android:allowBackup="true"',
        'description' => 'desc',
        'recommendation' => 'fix it',
        'cwe' => 'CWE-312',
        'reference' => '',
        'hash' => 'ccccccccdddddddd'
      }
    ]
  }.freeze

  def setup
    @report = JSON.parse(JSON.generate(SAMPLE))
  end

  def test_version
    assert_match(/\A\d+\.\d+\.\d+\z/, ReportTools::VERSION)
  end

  def test_load_report_from_hash
    loaded = ReportTools.load_report(@report)
    assert_equal 2, loaded['findings'].size
  end

  def test_load_report_from_json_string
    loaded = ReportTools.load_report(JSON.generate(@report))
    assert_equal 'com.example.vuln', loaded['package']
  end

  def test_load_report_rejects_garbage
    assert_raises(ReportTools::Error) { ReportTools.load_report('{"findings": 3}') }
    assert_raises(ReportTools::Error) { ReportTools.load_report('not json') }
  end

  def test_counts_and_worst
    counts = ReportTools.counts(@report)
    assert_equal 1, counts['Critical']
    assert_equal 1, counts['Medium']
    assert_equal 0, counts['High']
    assert_equal 'Critical', ReportTools.worst(@report)
  end

  def test_sorted_findings
    rules = ReportTools.sorted_findings(@report).map(&:rule_id)
    assert_equal %w[AMS-DEBUGGABLE AMS-ALLOW-BACKUP], rules
  end

  def test_csv_export
    csv = ReportTools.to_csv(@report)
    lines = csv.lines
    assert_equal "severity,rule_id,subject,evidence,cwe,hash\n", lines[0]
    assert_equal 3, lines.size
    assert_includes lines[1], 'Critical,AMS-DEBUGGABLE,application'
  end

  def test_csv_quotes_commas
    report = JSON.parse(JSON.generate(SAMPLE))
    report['findings'][0]['evidence'] = 'a,b,"c"'
    csv = ReportTools.to_csv(report)
    assert_includes csv, '"a,b,""c"""'
  end

  def test_markdown_export
    markdown = ReportTools.to_markdown(@report)
    assert_includes markdown, '# Android Manifest Analyzer report'
    assert_includes markdown, '**Package:** `com.example.vuln`'
    assert_includes markdown, '| Critical | 1 |'
    assert_includes markdown, 'AMS-DEBUGGABLE'
  end

  def test_markdown_truncates
    report = JSON.parse(JSON.generate(SAMPLE))
    report['findings'] = Array.new(5) { |i| SAMPLE['findings'][1].merge('subject' => "s#{i}") }
    markdown = ReportTools.to_markdown(report, max_rows: 2)
    assert_includes markdown, '3 further finding(s) omitted'
  end

  def test_sarif_export
    sarif = ReportTools.to_sarif(@report)
    assert_equal '2.1.0', sarif['version']
    assert_equal 'android-manifest-analyzer', sarif['runs'][0]['tool']['driver']['name']
    results = sarif['runs'][0]['results']
    assert_equal 2, results.size
    assert_equal 'error', results[0]['level']
    assert_equal 'warning', results[1]['level']
    assert_equal 'CWE-489', results[0]['properties']['cwe']
    assert JSON.generate(sarif).include?('AMS-DEBUGGABLE')
  end

  def test_sarif_levels
    assert_equal 'error', ReportTools.sarif_level('High')
    assert_equal 'note', ReportTools.sarif_level('Low')
    assert_equal 'none', ReportTools.sarif_level('Info')
  end

  def test_diff
    after = JSON.parse(JSON.generate(SAMPLE))
    after['findings'] = [SAMPLE['findings'][1], SAMPLE['findings'][0]]
    diff = ReportTools.diff(@report, after)
    assert_empty diff['introduced']
    assert_empty diff['fixed']

    after['findings'] = [SAMPLE['findings'][1], SAMPLE['findings'][0].merge('rule_id' => 'AMS-NEW')]
    diff = ReportTools.diff(@report, after)
    assert_equal ['AMS-NEW'], diff['introduced'].map(&:rule_id)
    assert_equal ['AMS-DEBUGGABLE'], diff['fixed'].map(&:rule_id)
    assert_equal 2, diff['before_total']
  end

  def test_writes_files
    if AMS_WASI
      skip 'WASI sandbox exposes no writable filesystem'
    end
    Dir.mktmpdir do |dir|
      path = File.join(dir, 'out.csv')
      assert_equal path, ReportTools.write_csv(@report, path)
      assert File.file?(path)
      markdown = File.join(dir, 'out.md')
      ReportTools.write_markdown(@report, markdown)
      assert_includes File.read(markdown), 'Android Manifest Analyzer'
      sarif_path = File.join(dir, 'out.sarif')
      ReportTools.write_sarif(@report, sarif_path)
      assert_equal '2.1.0', JSON.parse(File.read(sarif_path))['version']
    end
  end
end
