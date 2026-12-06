<#
.SYNOPSIS
    Android Manifest Analyzer - JSON report parser for PowerShell.

.DESCRIPTION
    Reads the JSON document produced by

        ./run.sh --json report.json AndroidManifest.xml

    and renders it as a table, CSV, Markdown, SARIF 2.1.0 or a one-line
    summary.  The parser is read-only: it never touches the scanned APK or
    manifest, and the exit code follows the analyser convention:

        0  no findings (or findings below -FailOn)
        1  findings at or above -FailOn
        2  usage or input error

    Requires Windows PowerShell 5.1+ or PowerShell 7+ (pwsh).  On Kali:

        sudo apt install powershell          # or the Microsoft package repo
        pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json

.PARAMETER Path
    Path to a report.json written by manifest-analyzer.

.PARAMETER Format
    Table (default), Json, Csv, Markdown, Sarif or Summary.

.PARAMETER Output
    Optional output file.  Without it the rendered text goes to stdout.

.PARAMETER FailOn
    Lowest severity that should produce exit code 1.  Default: Info, i.e. any
    finding fails.  Use -FailOn High to fail only on High and Critical.

.PARAMETER Top
    Limit the number of findings shown in the Table output (0 = all).

.PARAMETER NoColor
    Disable ANSI/console colours (NO_COLOR in the environment does the same).

.PARAMETER SelfTest
    Run built-in assertions against an in-memory sample document and exit.

.EXAMPLE
    pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Summary

.EXAMPLE
    pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Sarif -Output report.sarif
#>

[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [string]$Path,

    [ValidateSet('Table', 'Json', 'Csv', 'Markdown', 'Sarif', 'Summary')]
    [string]$Format = 'Table',

    [string]$Output,

    [ValidateSet('Critical', 'High', 'Medium', 'Low', 'Info')]
    [string]$FailOn = 'Info',

    [int]$Top = 0,

    [switch]$NoColor,

    [switch]$SelfTest
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:ToolName = 'android-manifest-analyzer'
$script:Version = '1.1.0'
$script:SarifInformationUri = 'https://github.com/mrdineshpathro'

# Severity -> rank (lower is worse).  Kept as an ordered list because
# Windows PowerShell 5.1 has no ordered dictionary literal guarantee.
$script:SeverityOrder = @('Critical', 'High', 'Medium', 'Low', 'Info')

function Get-SeverityRank {
    param([string]$Severity)
    $index = [Array]::IndexOf($script:SeverityOrder, $Severity)
    if ($index -lt 0) { return 99 }
    return $index
}

function Test-UseColor {
    if ($NoColor) { return $false }
    if ($env:NO_COLOR) { return $false }
    if ($env:TERM -eq 'dumb') { return $false }
    return $true
}

function Write-SeverityLine {
    param([string]$Text, [string]$Severity)
    $color = switch ($Severity) {
        'Critical' { 'Red' }
        'High' { 'DarkYellow' }
        'Medium' { 'Yellow' }
        'Low' { 'Cyan' }
        default { 'DarkGray' }
    }
    if (Test-UseColor) {
        Write-Host $Text -ForegroundColor $color
    }
    else {
        Write-Output $Text
    }
}

function ConvertTo-ReportObject {
    <# Parses a report file and validates the pieces this script relies on. #>
    param([string]$ReportPath)

    if ([string]::IsNullOrWhiteSpace($ReportPath)) {
        throw 'no report path given'
    }
    if (-not (Test-Path -LiteralPath $ReportPath -PathType Leaf)) {
        throw ("report not found: {0}" -f $ReportPath)
    }
    $raw = Get-Content -LiteralPath $ReportPath -Raw -Encoding UTF8
    if ([string]::IsNullOrWhiteSpace($raw)) {
        throw ("report is empty: {0}" -f $ReportPath)
    }
    try {
        $report = $raw | ConvertFrom-Json
    }
    catch {
        throw ("report is not valid JSON: {0}" -f $_.Exception.Message)
    }
    if (-not ($report.PSObject.Properties.Name -contains 'findings')) {
        throw 'report has no "findings" array - is this a manifest-analyzer report?'
    }
    return $report
}

function Get-ReportFindings {
    param($Report)
    $items = @()
    foreach ($finding in @($Report.findings)) {
        if ($null -eq $finding) { continue }
        $severity = 'Info'
        if ($finding.PSObject.Properties.Name -contains 'severity' -and $finding.severity) {
            $severity = [string]$finding.severity
        }
        $items += [pscustomobject]@{
            Severity       = $severity
            Rank           = Get-SeverityRank $severity
            RuleId         = [string]$finding.rule_id
            Title          = [string]$finding.title
            Subject        = [string]$finding.subject
            Evidence       = [string]$finding.evidence
            Cwe            = [string]$finding.cwe
            Hash           = [string]$finding.hash
            Reference      = [string]$finding.reference
            Description    = [string]$finding.description
            Recommendation = [string]$finding.recommendation
        }
    }
    # Stable multi-key sort: worst first, then rule id, then subject.
    $sorted = @($items | Sort-Object -Property @{ Expression = 'Rank'; Ascending = $true },
        @{ Expression = 'RuleId'; Ascending = $true },
        @{ Expression = 'Subject'; Ascending = $true })
    # Emit with the unary comma so an empty report still arrives as an array,
    # not as $null.
    return ,$sorted
}

# Normalise a findings collection: $null and scalars become a real array.
function ConvertTo-FindingArray {
    [OutputType([object[]])]
    param([object[]]$Findings)
    $result = @()
    if ($null -ne $Findings) {
        $result = @($Findings)
    }
    return ,$result
}

function Get-SeverityCounts {
    param([object[]]$Findings)
    $counts = [ordered]@{ Critical = 0; High = 0; Medium = 0; Low = 0; Info = 0 }
    foreach ($finding in (ConvertTo-FindingArray $Findings)) {
        if ($counts.Contains($finding.Severity)) {
            $counts[$finding.Severity]++
        }
    }
    return $counts
}

function Get-WorstSeverity {
    param([object[]]$Findings)
    $items = ConvertTo-FindingArray $Findings
    foreach ($severity in $script:SeverityOrder) {
        foreach ($finding in $items) {
            if ($finding.Severity -eq $severity) { return $severity }
        }
    }
    return 'Clean'
}

function ConvertTo-SummaryText {
    param($Report, [object[]]$Findings)
    $counts = Get-SeverityCounts $Findings
    $package = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'package' -and $Report.package) {
        $package = [string]$Report.package
    }
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target' -and $Report.target) {
        $target = [string]$Report.target
    }
    $parts = @()
    foreach ($key in $script:SeverityOrder) {
        $parts += ('{0}={1}' -f $key.ToLowerInvariant(), $counts[$key])
    }
    $worst = Get-WorstSeverity $Findings
    $count = (ConvertTo-FindingArray $Findings).Count
    return ('{0} [{1}]: {2} finding(s), worst={3} ({4})' -f `
            $target, $package, $count, $worst, ($parts -join ' '))
}

function ConvertTo-TableText {
    param([object[]]$Findings)
    # A single finding arrives as a bare object and an empty one as $null;
    # neither has .Count under Set-StrictMode -Version Latest.
    $rows = ConvertTo-FindingArray $Findings
    $total = $rows.Count
    if ($Top -gt 0 -and $total -gt $Top) {
        $rows = @($rows[0..($Top - 1)])
    }
    $lines = @()
    $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f 'SEVERITY', 'RULE', 'SUBJECT', 'EVIDENCE')
    $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f ('-' * 8), ('-' * 31), ('-' * 27), ('-' * 30))
    foreach ($row in $rows) {
        $evidence = $row.Evidence
        if ($evidence.Length -gt 60) { $evidence = $evidence.Substring(0, 57) + '...' }
        $subject = $row.Subject
        if ($subject.Length -gt 27) { $subject = $subject.Substring(0, 24) + '...' }
        $rule = $row.RuleId
        if ($rule.Length -gt 31) { $rule = $rule.Substring(0, 28) + '...' }
        $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f $row.Severity, $rule, $subject, $evidence)
    }
    if ($Top -gt 0 -and $total -gt $Top) {
        $lines += ('... {0} more finding(s) not shown (-Top 0 for all)' -f ($total - $Top))
    }
    if ($total -eq 0) {
        $lines += 'no findings'
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-CsvText {
    param([object[]]$Findings)
    $lines = @('severity,rule_id,subject,evidence,cwe,hash')
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $fields = @($row.Severity, $row.RuleId, $row.Subject, $row.Evidence, $row.Cwe, $row.Hash)
        $escaped = foreach ($field in $fields) {
            if ($null -eq $field) { '""' }
            elseif ($field -match '[",\r\n]') { '"' + ($field -replace '"', '""') + '"' }
            else { $field }
        }
        $lines += ($escaped -join ',')
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-MarkdownText {
    param($Report, [object[]]$Findings)
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target') { $target = [string]$Report.target }
    $summary = ConvertTo-SummaryText $Report $Findings
    $lines = @()
    $lines += '# Android Manifest Analyzer'
    $lines += ''
    $lines += ('**Target:** `{0}`  ' -f $target)
    $lines += ('**Summary:** {0}' -f $summary)
    $lines += ''
    $lines += '| Severity | Rule | Subject | Evidence | CWE |'
    $lines += '| --- | --- | --- | --- | --- |'
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $cells = @($row.Severity, $row.RuleId, $row.Subject, $row.Evidence, $row.Cwe) | ForEach-Object {
            if ($null -eq $_) { '' } else { ([string]$_) -replace '\|', '\|' }
        }
        $lines += ('| {0} |' -f ($cells -join ' | '))
    }
    if ((ConvertTo-FindingArray $Findings).Count -eq 0) {
        $lines += ''
        $lines += '_No findings._'
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-SarifLevel {
    param([string]$Severity)
    switch ($Severity) {
        'Critical' { 'error' }
        'High' { 'error' }
        'Medium' { 'warning' }
        'Low' { 'note' }
        default { 'none' }
    }
}

function ConvertTo-SarifObject {
    param($Report, [object[]]$Findings)
    $rules = @()
    $seen = @{}
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        if ($seen.ContainsKey($row.RuleId)) { continue }
        $seen[$row.RuleId] = $true
        $rules += [ordered]@{
            id                   = $row.RuleId
            name                 = $row.Title
            shortDescription     = [ordered]@{ text = $row.Title }
            fullDescription      = [ordered]@{ text = $row.Description }
            help                 = [ordered]@{ text = $row.Recommendation }
            defaultConfiguration = [ordered]@{ level = (ConvertTo-SarifLevel $row.Severity) }
            properties           = [ordered]@{ tags = @('android', 'manifest', 'security', $row.Cwe) }
        }
    }
    $results = @()
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $results += [ordered]@{
            ruleId              = $row.RuleId
            level               = (ConvertTo-SarifLevel $row.Severity)
            message             = [ordered]@{ text = ('{0}: {1}' -f $row.Title, $row.Evidence) }
            partialFingerprints = [ordered]@{ 'manifestSentinelHash/v1' = $row.Hash }
            properties          = [ordered]@{ severity = $row.Severity; subject = $row.Subject; cwe = $row.Cwe }
        }
    }
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target') { $target = [string]$Report.target }
    return [ordered]@{
        version   = '2.1.0'
        '$schema' = 'https://json.schemastore.org/sarif-2.1.0.json'
        runs      = @(
            [ordered]@{
                tool    = [ordered]@{
                    driver = [ordered]@{
                        name            = $script:ToolName
                        informationUri  = $script:SarifInformationUri
                        semanticVersion = $script:Version
                        rules           = $rules
                    }
                }
                results = $results
                properties = [ordered]@{ target = $target }
            }
        )
    }
}

function Invoke-SelfTest {
    $report = [pscustomobject]@{
        tool     = 'android-manifest-analyzer'
        version  = '1.0.0'
        target   = 'samples/vulnerable-manifest.xml'
        package  = 'com.example.vuln'
        findings = @(
            [pscustomobject]@{ rule_id = 'AMS-DEBUGGABLE'; title = 'Application is debuggable'; severity = 'Critical'; subject = 'application'; evidence = 'android:debuggable="true"'; cwe = 'CWE-489'; hash = 'aaaaaaaabbbbbbbb'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' },
            [pscustomobject]@{ rule_id = 'AMS-CLEARTEXT'; title = 'Cleartext traffic allowed'; severity = 'High'; subject = 'application'; evidence = 'usesCleartextTraffic="true"'; cwe = 'CWE-319'; hash = 'ccccccccdddddddd'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' },
            [pscustomobject]@{ rule_id = 'AMS-MIN-SDK'; title = 'Old minSdkVersion'; severity = 'Low'; subject = 'uses-sdk'; evidence = 'minSdkVersion=19'; cwe = 'CWE-1104'; hash = 'eeeeeeeeffffffff'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
        )
    }
    $script:checks = 0
    $script:failures = 0
    function Assert-True {
        param([bool]$Condition, [string]$Name)
        $script:checks = $script:checks + 1
        if (-not $Condition) {
            $script:failures = $script:failures + 1
            Write-Host ("FAIL {0}" -f $Name) -ForegroundColor Red
        }
    }
    $findings = Get-ReportFindings $report
    Assert-True ($findings.Count -eq 3) 'three findings parsed'
    Assert-True ($findings[0].Severity -eq 'Critical') 'worst finding first'
    Assert-True ((Get-WorstSeverity $findings) -eq 'Critical') 'worst severity is Critical'
    Assert-True ((Get-WorstSeverity @()) -eq 'Clean') 'empty report is clean'
    $counts = Get-SeverityCounts $findings
    Assert-True ($counts['Critical'] -eq 1 -and $counts['High'] -eq 1 -and $counts['Low'] -eq 1) 'severity counts'
    Assert-True ((Get-SeverityRank 'Critical') -lt (Get-SeverityRank 'Info')) 'rank ordering'
    Assert-True ((Get-SeverityRank 'Bogus') -eq 99) 'unknown severity ranks last'
    $summary = ConvertTo-SummaryText $report $findings
    Assert-True ($summary -like '*com.example.vuln*') 'summary contains package'
    Assert-True ($summary -like '*3 finding(s)*') 'summary contains count'
    $csv = ConvertTo-CsvText $findings
    Assert-True ($csv.Split("`n")[0].Trim() -eq 'severity,rule_id,subject,evidence,cwe,hash') 'csv header'
    Assert-True ($csv -like '*AMS-DEBUGGABLE*') 'csv rows'
    $md = ConvertTo-MarkdownText $report $findings
    Assert-True ($md -like '*| Severity | Rule |*') 'markdown header'
    $sarif = ConvertTo-SarifObject $report $findings
    Assert-True ($sarif.version -eq '2.1.0') 'sarif version'
    Assert-True ($sarif.runs[0].results.Count -eq 3) 'sarif results'
    Assert-True ($sarif.runs[0].results[0].level -eq 'error') 'critical maps to error'
    Assert-True ($sarif.runs[0].tool.driver.rules.Count -eq 3) 'sarif rules deduped'
    $table = ConvertTo-TableText (Get-ReportFindings ([pscustomobject]@{ findings = @() }))
    Assert-True ($table -like '*no findings*') 'empty table mentions no findings'
    $one = ConvertTo-TableText (Get-ReportFindings ([pscustomobject]@{ findings = @(
        [pscustomobject]@{ rule_id = 'AMS-TEST-ONLY'; title = 't'; severity = 'High'; subject = 's'; evidence = 'e'; cwe = 'CWE-1'; hash = 'h'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
    ) }))
    Assert-True ($one -like '*AMS-TEST-ONLY*') 'single finding table'
    $oneSummary = ConvertTo-SummaryText ([pscustomobject]@{ target = 't'; package = 'p'; findings = @() }) (Get-ReportFindings ([pscustomobject]@{ findings = @(
        [pscustomobject]@{ rule_id = 'AMS-TEST-ONLY'; title = 't'; severity = 'High'; subject = 's'; evidence = 'e'; cwe = 'CWE-1'; hash = 'h'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
    ) }))
    Assert-True ($oneSummary -like '*1 finding(s)*') 'single finding summary'
    $escaped = ConvertTo-CsvText @([pscustomobject]@{ Severity = 'High'; RuleId = 'X'; Subject = 'a,"b'; Evidence = ''; Cwe = ''; Hash = 'h' })
    Assert-True ($escaped -like '*"a,""b"*') 'csv quoting'
    if ($script:failures -eq 0) {
        Write-Host ("Invoke-ManifestReport self-test: {0} checks passed" -f $script:checks) -ForegroundColor Green
        return 0
    }
    Write-Host ("Invoke-ManifestReport self-test: {0} check(s) FAILED" -f $script:failures) -ForegroundColor Red
    return 1
}

if ($SelfTest) {
    exit (Invoke-SelfTest)
}

try {
    $report = ConvertTo-ReportObject $Path
}
catch {
    [Console]::Error.WriteLine(('manifest-report: {0}' -f $_.Exception.Message))
    exit 2
}

$findings = ConvertTo-FindingArray (Get-ReportFindings $report)
$body = $null
switch ($Format) {
    'Json' { $body = ConvertTo-Json -InputObject @($findings) -Depth 5 }
    'Csv' { $body = ConvertTo-CsvText $findings }
    'Markdown' { $body = ConvertTo-MarkdownText $report $findings }
    'Sarif' { $body = ConvertTo-Json -InputObject (ConvertTo-SarifObject $report $findings) -Depth 8 }
    'Summary' { $body = ConvertTo-SummaryText $report $findings }
    default { $body = ConvertTo-TableText $findings }
}

if ($Output) {
    $parent = Split-Path -Parent $Output
    if ($parent -and -not (Test-Path -LiteralPath $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }
    Set-Content -LiteralPath $Output -Value $body -Encoding UTF8
    Write-Output ('wrote {0} ({1} finding(s), {2})' -f $Output, $findings.Count, $Format)
}
else {
    if ($Format -eq 'Table' -and (Test-UseColor) -and $findings.Count -gt 0) {
        # Coloured the way the Python banner is: only the severity column is
        # tinted, the rest of the line stays in the terminal foreground.
        $limit = $findings.Count
        if ($Top -gt 0 -and $Top -lt $limit) { $limit = $Top }
        $width = 9
        foreach ($sev in $findings.Severity) {
            if ($sev.Length -gt $width) { $width = $sev.Length }
        }
        $headerSeverity = 'SEVERITY'.PadRight($width)
        Write-Output ('{0} {1,-32} {2}' -f $headerSeverity, 'RULE', 'SUBJECT')
        for ($i = 0; $i -lt $limit; $i++) {
            $row = $findings[$i]
            $padded = $row.Severity.PadRight($width)
            Write-SeverityLine ('{0} {1,-32} {2}' -f $padded, $row.RuleId, $row.Subject) $row.Severity
        }
        $note = ('{0} finding(s), worst={1}' -f $findings.Count, (Get-WorstSeverity $findings))
        if ($limit -lt $findings.Count) {
            $note += (' ({0} more not shown, -Top 0 for all)' -f ($findings.Count - $limit))
        }
        Write-Output $note
    }
    else {
        Write-Output $body
    }
}

$threshold = Get-SeverityRank $FailOn
foreach ($finding in $findings) {
    if ($finding.Rank -le $threshold) { exit 1 }
}
exit 0
