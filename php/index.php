<?php
/**
 * Android Manifest Analyzer - read-only SQLite dashboard.
 *
 * A single-file dashboard over the scan history written by
 * `manifest-analyzer --db reports/history.db`. It only issues SELECT
 * statements; the database is opened read-only and the analysed APK or
 * manifest is never touched.
 *
 * Serve it on Kali:
 *
 *     php -S 127.0.0.1:8080 -t php
 *     # then open http://127.0.0.1:8080/
 *
 * Point it at another database with the MANIFEST_HISTORY environment
 * variable or the ?db= query parameter (both are restricted to files that
 * already exist; the dashboard can never create a database).
 */

declare(strict_types=1);

const APP_NAME = 'Android Manifest Analyzer';
const APP_VERSION = '1.0.0';
const GITHUB_URL = 'https://github.com/mrdineshpathro';
const INSTAGRAM_URL = 'https://www.instagram.com/mr_dineshpatro';
const COFFEE_URL = 'https://buymeacoffee.com/mrdineshpathro';

/** First-run page shown before any scan has been recorded. */
function render_empty_state(): void
{
    http_response_code(200);
    render_header('History');
    echo '<section class="panel"><h2>No scan history yet</h2>' . "\n";
    echo '<p>The dashboard reads <code>reports/history.db</code> in read-only mode. '
        . 'Record a scan first:</p>' . "\n";
    echo '<pre><code>./run.sh --db reports/history.db samples/vulnerable-manifest.xml</code></pre>' . "\n";
    echo '<p>Then reload this page.</p></section>' . "\n";
    render_footer();
}

/** Locate the history database, refusing anything that does not exist yet. */
function resolve_database(): string
{
    $candidates = [];
    if (isset($_GET['db']) && is_string($_GET['db'])) {
        $candidates[] = $_GET['db'];
    }
    $env = getenv('MANIFEST_HISTORY');
    if (is_string($env) && $env !== '') {
        $candidates[] = $env;
    }
    $candidates[] = dirname(__DIR__) . '/reports/history.db';

    foreach ($candidates as $candidate) {
        $path = realpath($candidate);
        if ($path !== false && is_file($path)) {
            return $path;
        }
        // php-wasm invokes the script with a host path; realpath() still
        // resolves it there, and SQLite opens the same host file.
    }
    // A missing database is an empty state, not a server fault: render a
    // friendly page with 200 so a fresh checkout works before the first scan.
    render_empty_state();
    exit;
}

function connect(string $path): PDO
{
    $dsn = 'sqlite:' . $path;
    $pdo = new PDO($dsn, null, null, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    // Belt and braces: make sure this connection can never write.
    $pdo->exec('PRAGMA query_only = ON');
    return $pdo;
}

function h(mixed $value): string
{
    return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function sev_class(string $severity): string
{
    return 'sev-' . strtolower($severity);
}

/** @return array<int,array<string,mixed>> */
function recent_scans(PDO $db, int $limit = 25): array
{
    $sql = <<<SQL
        SELECT id, scanned_at, package, target, findings,
               critical, high, medium, low, info, exit_code, duration_ms
          FROM scans
         ORDER BY id DESC
         LIMIT :limit
        SQL;
    $stmt = $db->prepare($sql);
    $stmt->bindValue(':limit', $limit, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

function scan_detail(PDO $db, int $id): ?array
{
    $stmt = $db->prepare('SELECT * FROM scans WHERE id = :id');
    $stmt->bindValue(':id', $id, PDO::PARAM_INT);
    $stmt->execute();
    $row = $stmt->fetch();
    return $row === false ? null : $row;
}

/** @return array<int,array<string,mixed>> */
function findings_for_scan(PDO $db, int $id): array
{
    $sql = <<<SQL
        SELECT rule_id, title, severity, subject, evidence, description,
               recommendation, cwe, reference, hash,
               CASE severity
                   WHEN 'Critical' THEN 0
                   WHEN 'High'     THEN 1
                   WHEN 'Medium'   THEN 2
                   WHEN 'Low'      THEN 3
                   ELSE 4
               END AS rank
          FROM findings
         WHERE scan_id = :id
         ORDER BY rank, rule_id, subject
        SQL;
    $stmt = $db->prepare($sql);
    $stmt->bindValue(':id', $id, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

/** @return array<string,int> */
function severity_totals(PDO $db): array
{
    $totals = ['Critical' => 0, 'High' => 0, 'Medium' => 0, 'Low' => 0, 'Info' => 0];
    $rows = $db->query(
        'SELECT severity, COUNT(*) AS n FROM findings GROUP BY severity'
    )->fetchAll();
    foreach ($rows as $row) {
        $totals[$row['severity']] = (int) $row['n'];
    }
    return $totals;
}

/** @return array<int,array<string,mixed>> */
function top_rules(PDO $db, int $limit = 8): array
{
    $stmt = $db->prepare(
        'SELECT rule_id, COUNT(*) AS occurrences, COUNT(DISTINCT scan_id) AS scans,'
        . ' MIN(severity) AS severity'
        . ' FROM findings GROUP BY rule_id ORDER BY occurrences DESC, rule_id LIMIT :limit'
    );
    $stmt->bindValue(':limit', $limit, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

function render_header(string $title): void
{
    echo "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n";
    echo '<meta name="viewport" content="width=device-width, initial-scale=1">' . "\n";
    echo '<title>' . h($title) . ' - ' . h(APP_NAME) . "</title>\n";
    echo '<link rel="stylesheet" href="style.css">' . "\n";
    echo "</head><body>\n<header class=\"topbar\">\n";
    echo '<a class="brand" href="./">' . h(APP_NAME) . "</a>\n";
    echo '<nav><a href="./">Scans</a><a href="?' . h(http_build_query(['view' => 'rules']))
        . '">Rules</a><a href="' . h(GITHUB_URL) . '" rel="noopener">GitHub</a></nav>' . "\n";
    echo "</header>\n<main>\n";
}

function render_footer(): void
{
    echo "</main>\n<footer>\n";
    echo '<span>' . h(APP_NAME) . ' v' . h(APP_VERSION) . ' &middot; read-only dashboard</span>' . "\n";
    echo '<span><a href="' . h(INSTAGRAM_URL) . '" rel="noopener">Instagram</a>'
        . ' &middot; <a href="' . h(COFFEE_URL) . '" rel="noopener">Buy me a coffee</a></span>' . "\n";
    echo "</footer>\n</body></html>\n";
}

function render_badge_row(array $scan): void
{
    $badges = [
        'Critical' => (int) $scan['critical'],
        'High' => (int) $scan['high'],
        'Medium' => (int) $scan['medium'],
        'Low' => (int) $scan['low'],
        'Info' => (int) $scan['info'],
    ];
    echo '<div class="badges">';
    foreach ($badges as $name => $count) {
        if ($count === 0) {
            continue;
        }
        echo '<span class="badge ' . h(sev_class($name)) . '">'
            . h($name) . ' ' . h((string) $count) . '</span>';
    }
    if ((int) $scan['findings'] === 0) {
        echo '<span class="badge sev-clean">clean</span>';
    }
    echo '</div>';
}

function render_index(PDO $db, string $dbPath): void
{
    $scans = recent_scans($db);
    $totals = severity_totals($db);
    $rules = top_rules($db);
    $totalFindings = array_sum($totals);
    $totalScans = (int) $db->query('SELECT COUNT(*) FROM scans')->fetchColumn();
    $clean = (int) $db->query('SELECT COUNT(*) FROM scans WHERE findings = 0')->fetchColumn();

    render_header('Scans');
    echo "<section class=\"cards\">\n";
    foreach ([
        ['Scans', $totalScans],
        ['Clean', $clean],
        ['Findings', $totalFindings],
        ['Critical', $totals['Critical']],
        ['High', $totals['High']],
    ] as [$label, $value]) {
        echo '<div class="card"><span class="card-label">' . h($label) . '</span>'
            . '<span class="card-value">' . h((string) $value) . "</span></div>\n";
    }
    echo "</section>\n";

    echo '<p class="muted">Database: <code>' . h($dbPath) . "</code> &middot; opened read-only</p>\n";

    echo "<section class=\"panel\"><h2>Recent scans</h2>\n";
    if ($scans === []) {
        echo '<p class="empty">No scans recorded yet. Run <code>./run.sh --db reports/history.db '
            . 'AndroidManifest.xml</code>.</p>' . "\n";
    } else {
        echo '<table class="grid"><thead><tr><th>#</th><th>When</th><th>Package</th>'
            . '<th>Findings</th><th>Severity</th><th>Target</th></tr></thead><tbody>' . "\n";
        foreach ($scans as $scan) {
            echo '<tr>';
            echo '<td><a href="?' . h(http_build_query(['scan' => (int) $scan['id']])) . '">'
                . h((string) $scan['id']) . '</a></td>';
            echo '<td class="nowrap">' . h(str_replace(['T', '+00:00'], [' ', 'Z'], (string) $scan['scanned_at'])) . '</td>';
            echo '<td><code>' . h($scan['package'] ?? '(unknown)') . '</code></td>';
            echo '<td>' . h((string) $scan['findings']) . '</td>';
            echo '<td>';
            render_badge_row($scan);
            echo '</td>';
            echo '<td class="path">' . h($scan['target']) . '</td>';
            echo "</tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";

    if ($rules !== []) {
        echo "<section class=\"panel\"><h2>Noisiest rules</h2>\n";
        echo '<table class="grid"><thead><tr><th>Rule</th><th>Severity</th>'
            . '<th>Occurrences</th><th>Scans</th></tr></thead><tbody>' . "\n";
        foreach ($rules as $rule) {
            echo '<tr><td><code>' . h($rule['rule_id']) . '</code></td><td>'
                . '<span class="badge ' . h(sev_class((string) $rule['severity'])) . '">'
                . h($rule['severity']) . '</span></td><td>' . h((string) $rule['occurrences'])
                . '</td><td>' . h((string) $rule['scans']) . "</td></tr>\n";
        }
        echo "</tbody></table>\n</section>\n";
    }

    render_footer();
}

function render_scan(PDO $db, int $id): void
{
    $scan = scan_detail($db, $id);
    if ($scan === null) {
        http_response_code(404);
        render_header('Not found');
        echo '<section class="panel"><h2>Scan not found</h2><p>No scan with id '
            . h((string) $id) . '.</p><p><a href="./">&larr; back to scans</a></p></section>' . "\n";
        render_footer();
        return;
    }
    $findings = findings_for_scan($db, $id);
    render_header('Scan #' . $id);

    echo "<section class=\"panel\">\n";
    echo '<p class="crumbs"><a href="./">&larr; all scans</a></p>' . "\n";
    echo '<h1>Scan #' . h((string) $scan['id']) . '</h1>' . "\n";
    echo '<dl class="facts">';
    foreach ([
        'Target' => $scan['target'],
        'Package' => $scan['package'] ?? '(unknown)',
        'Version' => trim(($scan['version_name'] ?? '') . ' (' . ($scan['version_code'] ?? '-') . ')'),
        'Scanned at' => $scan['scanned_at'],
        'Duration' => $scan['duration_ms'] . ' ms',
        'Tool version' => $scan['tool_version'],
        'Exit code' => $scan['exit_code'],
        'Findings' => $scan['findings'],
    ] as $label => $value) {
        echo '<div><dt>' . h($label) . '</dt><dd>' . h((string) $value) . '</dd></div>';
    }
    echo '</dl>' . "\n";
    render_badge_row($scan);
    echo "</section>\n";

    echo "<section class=\"panel\"><h2>Findings</h2>\n";
    if ($findings === []) {
        echo '<p class="empty">No findings &mdash; this manifest passed every rule.</p>' . "\n";
    } else {
        echo '<table class="grid findings"><thead><tr><th>Severity</th><th>Rule</th>'
            . '<th>Subject</th><th>Detail</th></tr></thead><tbody>' . "\n";
        foreach ($findings as $f) {
            echo "<tr>\n";
            echo '<td><span class="badge ' . h(sev_class((string) $f['severity'])) . '">'
                . h($f['severity']) . '</span></td>';
            echo '<td><code>' . h($f['rule_id']) . '</code><br><span class="muted">'
                . h($f['title']) . '</span></td>';
            echo '<td><code>' . h($f['subject']) . '</code></td>';
            echo '<td>';
            if (!empty($f['evidence'])) {
                echo '<p class="evidence">' . h($f['evidence']) . '</p>';
            }
            if (!empty($f['description'])) {
                echo '<p>' . h($f['description']) . '</p>';
            }
            if (!empty($f['recommendation'])) {
                echo '<p class="fix"><strong>Fix:</strong> ' . h($f['recommendation']) . '</p>';
            }
            $tail = [];
            if (!empty($f['cwe'])) {
                $tail[] = h($f['cwe']);
            }
            if (!empty($f['reference'])) {
                $tail[] = '<a href="' . h($f['reference']) . '" rel="noopener">reference</a>';
            }
            if (!empty($f['hash'])) {
                $tail[] = '<span class="muted" title="finding hash (FNV-1a)">#' . h(substr((string) $f['hash'], 0, 8)) . '</span>';
            }
            if ($tail !== []) {
                echo '<p class="meta">' . implode(' &middot; ', $tail) . '</p>';
            }
            echo '</td>' . "\n</tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";
    render_footer();
}

function render_rules(PDO $db): void
{
    $rows = $db->query(
        'SELECT rule_id, MIN(severity) AS severity, COUNT(*) AS occurrences,'
        . ' COUNT(DISTINCT scan_id) AS scans, MIN(scan_id) AS first_scan, MAX(scan_id) AS last_scan'
        . ' FROM findings GROUP BY rule_id ORDER BY rule_id'
    )->fetchAll();
    render_header('Rules');
    echo "<section class=\"panel\"><h2>Rule coverage</h2>\n";
    if ($rows === []) {
        echo '<p class="empty">No findings recorded yet.</p>' . "\n";
    } else {
        echo '<table class="grid"><thead><tr><th>Rule</th><th>Severity</th><th>Occurrences</th>'
            . '<th>Scans</th><th>First scan</th><th>Last scan</th></tr></thead><tbody>' . "\n";
        foreach ($rows as $row) {
            echo '<tr><td><code>' . h($row['rule_id']) . '</code></td><td>'
                . '<span class="badge ' . h(sev_class((string) $row['severity'])) . '">'
                . h($row['severity']) . '</span></td><td>' . h((string) $row['occurrences'])
                . '</td><td>' . h((string) $row['scans']) . '</td><td>'
                . h((string) $row['first_scan']) . '</td><td>' . h((string) $row['last_scan'])
                . "</td></tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";
    render_footer();
}

$dbPath = resolve_database();
$db = connect($dbPath);

$scanId = isset($_GET['scan']) ? (int) $_GET['scan'] : 0;
$view = isset($_GET['view']) && is_string($_GET['view']) ? $_GET['view'] : '';

if ($scanId > 0) {
    render_scan($db, $scanId);
} elseif ($view === 'rules') {
    render_rules($db);
} else {
    render_index($db, $dbPath);
}
