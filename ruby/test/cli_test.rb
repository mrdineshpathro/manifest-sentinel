# frozen_string_literal: true

# End-to-end test for bin/report-tools.rb using the real analyzer fixture.
$LOAD_PATH.unshift(File.expand_path('../lib', __dir__))
require 'minitest/autorun'
require 'json'
require 'open3'
require 'tmpdir'
require 'rbconfig'

class CliTest < Minitest::Test
  RUBY = RbConfig.ruby
  BIN = File.expand_path('../bin/report-tools.rb', __dir__)
  FIXTURE = File.expand_path('../../tests/fixtures/report-sample.json', __dir__)

  def run_tool(*args)
    Open3.capture3(RUBY, BIN, *args)
  end

  def test_summary
    out, err, status = run_tool('summary', FIXTURE)
    assert status.success?, err
    assert_match(/com\.example\.vuln: 3 finding\(s\)/, out)
    assert_match(/worst=Critical/, out)
  end

  def test_csv_and_markdown_and_sarif
    Dir.mktmpdir do |dir|
      csv = File.join(dir, 'r.csv')
      _, err, status = run_tool('csv', FIXTURE, csv)
      assert status.success?, err
      assert_match(/severity,rule_id/, File.read(csv))

      md = File.join(dir, 'r.md')
      _, err, status = run_tool('markdown', FIXTURE, md)
      assert status.success?, err
      assert_match(/Android Manifest Analyzer report/, File.read(md))

      sarif = File.join(dir, 'r.sarif')
      _, err, status = run_tool('sarif', FIXTURE, sarif)
      assert status.success?, err
      assert_equal '2.1.0', JSON.parse(File.read(sarif))['version']
    end
  end

  def test_usage_and_errors
    _, _, status = run_tool
    assert_equal 2, status.exitstatus
    _, err, status = run_tool('summary', '/does/not/exist.json')
    assert_equal 2, status.exitstatus
    assert_match(/cannot read report/, err)
  end
end
