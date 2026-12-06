#!/usr/bin/env ruby
# frozen_string_literal: true

# report-tools.rb - CLI wrapper around lib/report_tools.rb
#
#   report-tools.rb csv      report.json [out.csv]
#   report-tools.rb markdown report.json [report.md]
#   report-tools.rb sarif    report.json [report.sarif]
#   report-tools.rb summary  report.json
#   report-tools.rb diff     before.json after.json
#   report-tools.rb --self-test         # exercises every renderer in memory
#
# Exit codes: 0 ok, 1 diff found regressions, 2 usage or input error.
require 'report_tools'

SAMPLE_REPORT = {
  'tool' => 'android-manifest-analyzer',
  'version' => ReportTools::VERSION,
  'target' => 'samples/vulnerable-manifest.xml',
  'package' => 'com.example.vuln',
  'findings' => [
    {
      'rule_id' => 'AMS-DEBUGGABLE', 'title' => 'Application is debuggable',
      'severity' => 'Critical', 'subject' => 'application',
      'evidence' => 'android:debuggable="true"', 'cwe' => 'CWE-489',
      'description' => 'Debug builds allow adb attach.',
      'recommendation' => 'Remove android:debuggable.',
      'reference' => 'https://developer.android.com/privacy-and-security/security-tips',
      'hash' => '4c1bcf9a4116280e'
    },
    {
      'rule_id' => 'AMS-CLEARTEXT-TRAFFIC', 'title' => 'Cleartext traffic allowed',
      'severity' => 'High', 'subject' => 'application',
      'evidence' => 'usesCleartextTraffic="true"', 'cwe' => 'CWE-319',
      'description' => 'HTTP is allowed.', 'recommendation' => 'Use TLS.',
      'reference' => 'https://developer.android.com/training/articles/security-config',
      'hash' => '9f1d6c1e5b8c2a11'
    }
  ]
}.freeze

# Self-test: no file access, so it runs even where the filesystem is empty.
def self_test
  checks = 0
  failures = 0
  assert = lambda do |condition, name|
    checks += 1
    next if condition

    failures += 1
    warn "FAIL #{name}"
  end
  report = SAMPLE_REPORT
  findings = ReportTools.findings(report)
  assert.call(findings.size == 2, 'two findings parsed')
  assert.call(findings.first.severity == 'Critical' || findings.last.severity == 'Critical', 'critical present')
  assert.call(ReportTools.worst(report) == 'Critical', 'worst is Critical')
  assert.call(ReportTools.counts(report)['High'] == 1, 'counts')
  assert.call(ReportTools.to_csv(report).lines.first.strip == 'severity,rule_id,subject,evidence,cwe,hash', 'csv header')
  assert.call(ReportTools.to_markdown(report).include?('| Severity |'), 'markdown table')
  sarif = ReportTools.to_sarif(report)
  assert.call(sarif['version'] == '2.1.0', 'sarif version')
  assert.call(sarif['runs'].first['results'].size == 2, 'sarif results')
  assert.call(ReportTools.diff(report, report)['introduced'].empty?, 'diff of identical reports is empty')
  assert.call(JSON.parse(JSON.generate(sarif)).dig('runs', 0, 'tool', 'driver', 'name') == 'android-manifest-analyzer', 'sarif json round trip')
  puts "report-tools self-test: #{checks} checks passed"
  STDOUT.flush
  failures.zero?
end

def usage
  warn <<~USAGE
    usage: report-tools.rb <csv|markdown|sarif|summary|diff> <report.json> [output]
    exit codes: 0 ok, 2 usage or input error
  USAGE
  exit 2
end

command = ARGV.shift
if command == '--self-test'
  # exit() would be swallowed inside the WASI shim; return a status the
  # runner (tools/ruby-shim.py) can read instead, and exit natively.
  AMS_SELF_TEST_OK = self_test
  AMS_SHIM_DONE = true
  exit(0)
end
usage if command.nil? || command.start_with?('-')

begin
  case command
  when 'csv'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    ReportTools.write_csv(report, ARGV[1] || path.sub(/\.json\z/, '') + '.csv')
  when 'markdown'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    output = ReportTools.to_markdown(report)
    if ARGV[1]
      File.write(ARGV[1], output)
    else
      puts output
      STDOUT.flush
    end
  when 'sarif'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    ReportTools.write_sarif(report, ARGV[1] || path.sub(/\.json\z/, '') + '.sarif')
  when 'summary'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    counts = ReportTools.counts(report)
    puts "#{report['target']}: #{report['findings'].size} finding(s), " \
         "worst=#{ReportTools.worst(report)} " \
         "(#{counts.map { |severity, count| "#{severity.downcase}=#{count}" }.join(' ')})"
    STDOUT.flush
  when 'diff'
    before = ReportTools.load_report(ARGV[0] || usage)
    after = ReportTools.load_report(ARGV[1] || usage)
    diff = ReportTools.diff(before, after)
    puts "introduced: #{diff['introduced'].size}"
    diff['introduced'].each { |f| puts "  + #{f.severity} #{f.rule_id} #{f.subject}" }
    puts "fixed: #{diff['fixed'].size}"
    diff['fixed'].each { |f| puts "  - #{f.severity} #{f.rule_id} #{f.subject}" }
    puts "before=#{diff['before_total']} after=#{diff['after_total']}"
    exit(diff['introduced'].empty? ? 0 : 1)
  else
    usage
  end
rescue ReportTools::Error => e
  warn "report-tools: #{e.message}"
  exit 2
end
