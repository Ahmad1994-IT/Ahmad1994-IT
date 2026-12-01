<#
.SYNOPSIS
    Read-only identity control checks on a synthetic CSV or an authorised export.
.DESCRIPTION
    Looks for active privileged accounts without MFA, leavers left enabled,
    and stale enabled accounts. NO AD module, tenant credentials or mutations.
    Equivalent functionality to audit.py for Windows PowerShell operators.
.EXAMPLE
    .\Audit-IdentityExport.ps1 -Path .\demo_accounts_at_risk.csv
#>
[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$Path)
$ErrorActionPreference = 'Stop'
$records = Import-Csv -LiteralPath $Path
$findings = New-Object System.Collections.Generic.List[object]
foreach ($user in $records) {
    if ([string]::IsNullOrWhiteSpace($user.user_id)) {
        throw 'Every row needs a nonblank user_id'
    }
    if ($user.enabled -notin @('true','false') -or $user.privileged -notin @('true','false') -or $user.mfa_enabled -notin @('true','false')) {
        throw "Invalid Boolean field for $($user.user_id)"
    }
    $enabled = [System.Convert]::ToBoolean($user.enabled)
    $privileged = [System.Convert]::ToBoolean($user.privileged)
    $mfa = [System.Convert]::ToBoolean($user.mfa_enabled)
    $age = 0
    if (-not [int]::TryParse($user.last_signin_days, [ref]$age) -or $age -lt 0) {
        throw "Invalid last_signin_days for $($user.user_id)"
    }
    if ($user.status -eq 'terminated' -and $enabled) {
        $findings.Add([pscustomobject]@{ Severity='HIGH'; User=$user.user_id; Finding='Terminated user remains enabled' })
    }
    if ($enabled -and $privileged -and -not $mfa) {
        $findings.Add([pscustomobject]@{ Severity='HIGH'; User=$user.user_id; Finding='Privileged account has no recorded MFA' })
    }
    if ($enabled -and $age -ge 90) {
        $findings.Add([pscustomobject]@{ Severity='MEDIUM'; User=$user.user_id; Finding='Stale enabled account' })
    }
}
$findings | Format-Table -AutoSize
Write-Host "Findings: $($findings.Count) | Read-only audit complete."
