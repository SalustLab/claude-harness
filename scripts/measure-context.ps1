<#
.SYNOPSIS
  Reproducible startup-context baseline for Claude Code, one CSV row per scenario x repetition x method.
.DESCRIPTION
  Methods:
    context  `claude -p "/context"`: Claude Code's own estimate of the window at startup. Its total excludes
             deferred tool schemas. No model call.
    api      `claude -p "Reply with exactly: ok" --output-format json`: tokens of the real first request
             (input + cache_creation + cache_read). Costs a little usage; skip with -SkipApi.
  Attribute cost per layer with context deltas; quote absolute size with api. Prompt caching changes price and
  latency, not window occupancy.

  Scenarios (each adds one layer to "platform"):
    platform        no settings, no MCP; built-in skills only
    harness         this repository installed into <Root>\harness-proj (project scope)
    user            your user settings, CLAUDE.md and skills; plugins and MCP off
    user+plugins    as user, with your plugins (their MCP servers stay off: --strict-mcp-config)
    full            your whole setup in an empty folder
    project         your whole setup inside -Project
    mcp-<name>      platform + one --mcp-config file per -McpConfig

  Root must have no ancestor CLAUDE.md or .claude\CLAUDE.md (e.g. not under the user profile): Claude Code loads
  those as project memory even with --setting-sources project. Nothing outside Root is changed.
.EXAMPLE
  .\scripts\measure-context.ps1 -Root D:\ctxbench -Reps 3 -Project D:\code\app -McpConfig .\c7.json
#>
param(
    [Parameter(Mandatory)][string]$Root,
    [int]$Reps = 3,
    [string]$Model = 'sonnet',
    [string]$Project,
    [string[]]$McpConfig,
    [string[]]$Only,
    [switch]$SkipApi
)
$ErrorActionPreference = 'Stop'
$Root = [IO.Path]::GetFullPath($Root)
for ($d = $Root; $d; $d = Split-Path $d -Parent) {
    foreach ($m in (Join-Path $d 'CLAUDE.md'), (Join-Path $d '.claude\CLAUDE.md')) {
        if (Test-Path $m) { throw "Root '$Root' inherits '$m'; choose a folder outside it." } }
}
$repo = Split-Path $PSScriptRoot -Parent
$empty = Join-Path $Root 'empty'; $hp = Join-Path $Root 'harness-proj'
New-Item -ItemType Directory -Force $empty, $hp | Out-Null
python (Join-Path $repo 'scripts\install.py') --project $hp --apply | Out-Null
$none = '--setting-sources='
$noPlugins = Join-Path $Root 'no-plugins.json'
$userSettings = Join-Path $env:USERPROFILE '.claude\settings.json'
$plugins = @{}
if (Test-Path $userSettings) {
    $ep = (Get-Content -Raw $userSettings | ConvertFrom-Json).enabledPlugins
    if ($ep) { foreach ($p in $ep.PSObject.Properties) { $plugins[$p.Name] = $false } }
}
[IO.File]::WriteAllText($noPlugins, (@{ enabledPlugins = $plugins } | ConvertTo-Json -Compress))

$scenarios = @(
    @('platform', $empty, @($none, '--strict-mcp-config')),
    @('harness', $hp, @('--setting-sources', 'project', '--strict-mcp-config')),
    @('user', $empty, @('--setting-sources', 'user', '--strict-mcp-config', '--settings', $noPlugins)),
    @('user+plugins', $empty, @('--setting-sources', 'user', '--strict-mcp-config')),
    @('full', $empty, @())
)
if ($Project) { $scenarios += , @('project', $Project, @()) }
foreach ($m in $McpConfig) {
    $scenarios += , @(('mcp-' + [IO.Path]::GetFileNameWithoutExtension($m)), $empty, @($none, '--strict-mcp-config', '--mcp-config', (Resolve-Path $m).Path))
}
if ($Only) { $scenarios = @($scenarios | Where-Object { $Only -contains $_[0] }) }

$cats = 'System prompt', 'System tools', 'MCP tools', 'MCP server instructions', 'Memory files', 'Skills', 'Messages',
    'MCP tools (deferred)', 'System tools (deferred)'
function ConvertTo-Tokens([string]$v) { if ($v -match '([\d.]+)k') { [double]$Matches[1] * 1000 } elseif ($v -match '([\d.]+)') { [double]$Matches[1] } }
$rows = New-Object System.Collections.ArrayList
foreach ($s in $scenarios) {
    for ($r = 1; $r -le $Reps; $r++) {
        Push-Location $s[1]
        try {
            $txt = (& claude -p '/context' --model $Model @($s[2]) 2>&1 | Out-String)
            $row = [ordered]@{ scenario = $s[0]; rep = $r; method = 'context'; total = $null }
            if ($txt -match '\*\*Tokens:\*\*\s*([\d.]+k?)') { $row.total = ConvertTo-Tokens $Matches[1] }
            foreach ($c in $cats) { $row[$c] = if ($txt -match ('\| ' + [regex]::Escape($c) + ' \| ([\d.]+k?) \|')) { ConvertTo-Tokens $Matches[1] } else { 0 } }
            [void]$rows.Add([pscustomobject]$row)
            if (-not $SkipApi) {
                $u = ((& claude -p 'Reply with exactly: ok' --model $Model --max-turns 1 --output-format json @($s[2]) 2>$null | Out-String) | ConvertFrom-Json).usage
                [void]$rows.Add([pscustomobject][ordered]@{ scenario = $s[0]; rep = $r; method = 'api'
                    total = $u.input_tokens + $u.cache_creation_input_tokens + $u.cache_read_input_tokens })
            }
        } finally { Pop-Location }
    }
    Write-Host "$($s[0]) done"
}
$csv = Join-Path $Root ('context-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '.csv')
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $csv
$base = @($rows | Where-Object { $_.scenario -eq 'platform' -and $_.method -eq 'context' })[0].total
$rows | Group-Object scenario, method | ForEach-Object {
    $v = @($_.Group.total | Where-Object { $_ } | Sort-Object)
    $med = if ($v.Count) { $v[[int][math]::Floor(($v.Count - 1) / 2)] }
    [pscustomobject]@{ scenario = $_.Group[0].scenario; method = $_.Group[0].method; n = $v.Count; median = $med
        spread = if ($v.Count) { $v[-1] - $v[0] }; delta_vs_platform = if ($_.Group[0].method -eq 'context' -and $base) { $med - $base } }
} | Format-Table -AutoSize | Out-String | Write-Host
Write-Host "CSV: $csv"
