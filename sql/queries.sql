-- Android Manifest Analyzer -- reporting queries
--
-- Read-only queries over the schema in sql/schema.sql.  They are used by the
-- PHP dashboard (php/index.php) and are handy from the sqlite3 shell:
--
--     sqlite3 -header -column reports/history.db < sql/queries.sql
--
-- Each statement is separated by a named comment so individual queries can be
-- lifted out with sed/awk.

-- name: recent_scans
-- The 20 most recent scans, newest first (dashboard landing page).
SELECT id,
       scanned_at,
       COALESCE(package, '(unknown)') AS package,
       target,
       findings,
       critical + high AS urgent,
       critical, high, medium, low, info,
       exit_code,
       tool_version,
       duration_ms
  FROM scans
 ORDER BY id DESC
 LIMIT 20;

-- name: scan_detail
-- One scan, with the worst severity present.  Bind :scan_id.
SELECT s.id,
       s.target,
       s.package,
       s.version_code,
       s.version_name,
       s.scanned_at,
       s.findings,
       s.critical, s.high, s.medium, s.low, s.info,
       s.exit_code,
       s.tool_version,
       s.duration_ms,
       CASE
           WHEN s.critical > 0 THEN 'Critical'
           WHEN s.high     > 0 THEN 'High'
           WHEN s.medium   > 0 THEN 'Medium'
           WHEN s.low      > 0 THEN 'Low'
           WHEN s.info     > 0 THEN 'Info'
           ELSE 'Clean'
       END AS worst
  FROM scans s
 WHERE s.id = :scan_id;

-- name: findings_for_scan
-- Findings of one scan, most severe first.  Bind :scan_id.
-- Severity ordering is explicit because the column is stored as text.
SELECT f.rule_id,
       f.title,
       f.severity,
       CASE f.severity
           WHEN 'Critical' THEN 0
           WHEN 'High'     THEN 1
           WHEN 'Medium'   THEN 2
           WHEN 'Low'      THEN 3
           ELSE 4
       END AS rank,
       f.subject,
       f.evidence,
       f.description,
       f.recommendation,
       f.cwe,
       f.reference,
       f.hash
  FROM findings f
 WHERE f.scan_id = :scan_id
 ORDER BY rank, f.rule_id, f.subject;

-- name: severity_totals
-- Findings per severity across every recorded scan.
SELECT severity,
       COUNT(*)             AS findings,
       COUNT(DISTINCT scan_id) AS scans
  FROM findings
 GROUP BY severity
 ORDER BY CASE severity
           WHEN 'Critical' THEN 0
           WHEN 'High'     THEN 1
           WHEN 'Medium'   THEN 2
           WHEN 'Low'      THEN 3
           ELSE 4
          END;

-- name: top_rules
-- The rules that fire most often, with the number of affected scans.
SELECT rule_id,
       MIN(severity) AS severity,
       COUNT(*)             AS occurrences,
       COUNT(DISTINCT scan_id) AS scans
  FROM findings
 GROUP BY rule_id
 ORDER BY occurrences DESC, rule_id
 LIMIT :limit;

-- name: recent_trend
-- Average findings per day for the last 14 days of scanning.
SELECT substr(scanned_at, 1, 10) AS day,
       COUNT(*)                 AS scans,
       SUM(findings)            AS findings,
       ROUND(AVG(findings), 2)  AS avg_findings,
       SUM(critical + high)     AS urgent
  FROM scans
 GROUP BY day
 ORDER BY day DESC
 LIMIT 14;

-- name: package_history
-- Every scan of one package, newest first.  Bind :package.
SELECT id, scanned_at, target, findings, critical, high, medium, low, info
  FROM scans
 WHERE package = :package
 ORDER BY id DESC;

-- name: package_delta
-- Difference between the newest and previous scan of a package.
-- Negative `findings_delta` means the app improved.
WITH ranked AS (
    SELECT id, package, scanned_at, findings,
           LAG(findings) OVER (PARTITION BY package ORDER BY id) AS previous
      FROM scans
)
SELECT id, package, scanned_at, findings, previous,
       findings - previous AS findings_delta
  FROM ranked
 WHERE previous IS NOT NULL
 ORDER BY id DESC
 LIMIT :limit;

-- name: clean_scans
-- Scans that produced no findings (exit code 0).
SELECT id, scanned_at, package, target, tool_version
  FROM scans
 WHERE findings = 0
 ORDER BY id DESC
 LIMIT 20;

-- name: rule_coverage
-- Which rules have ever fired and their first/last appearance.
SELECT rule_id,
       COUNT(*)        AS occurrences,
       MIN(scan_id)    AS first_scan,
       MAX(scan_id)    AS last_scan
  FROM findings
 GROUP BY rule_id
 ORDER BY rule_id;
