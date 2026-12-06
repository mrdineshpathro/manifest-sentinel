#!/usr/bin/env ruby
# frozen_string_literal: true

# report-tools.rb - CLI wrapper around lib/report_tools.rb
#
#   report-tools.rb csv      report.json [out.csv]
#   report-tools.rb markdown report.json [report.md]
#   report-tools.rb sarif    report.json [report.sarif]
#   report-tools.rb summary  report.json
#   report-tools.rb diff     before.json after.json
#   report-tools.rb --self-test
require 'report_tools'

def usage
  warn <<~USAGE
    usage: report-tools.rb <csv|markdown|sarif|summary|diff> <report.json> [output]
    exit codes: 0 ok, 2 usage or input error
  USAGE
  exit 2
end

command = ARGV.shift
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
