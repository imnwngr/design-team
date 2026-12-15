[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$Destination = (Join-Path $HOME '.agents/skills/design-team'),
    [Alias('IncludeUpstream')]
    [switch]$InstallAllSkills
)

$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot '../skills/design-team'
$target = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Destination)
if ((Test-Path -LiteralPath $target) -and !$InstallAllSkills) {
    throw "Destination already exists: $target"
}
if ($InstallAllSkills) {
    . (Join-Path $PSScriptRoot 'Resolve-Python.ps1')
    $python = Resolve-Python
    $pythonArguments = @($python.Arguments)
    if (!(Get-Command git -ErrorAction SilentlyContinue)) { throw 'Git is required to install upstream skills.' }
    if ($WhatIfPreference) {
        Write-Output "Would install or skip existing Design Team at $target"
        & $python.Executable @pythonArguments (Join-Path $PSScriptRoot 'install-upstream.py') $target --preview
        if ($LASTEXITCODE -ne 0) { throw 'Could not preview upstream installation.' }
        return
    }
}
if (!(Test-Path -LiteralPath $target) -and $PSCmdlet.ShouldProcess($target, 'Install Design Team skill')) {


    $source = (Resolve-Path -LiteralPath $source).Path
    $separator = [IO.Path]::DirectorySeparatorChar
    if ($target.StartsWith("$source$separator", [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Choose a destination outside the source skill directory.'
    }
    $parent = Split-Path -Parent $target
    [IO.Directory]::CreateDirectory($parent) | Out-Null
    $stage = Join-Path $parent ([IO.Path]::GetRandomFileName())
    New-Item -ItemType Directory -Path $stage -ErrorAction Stop | Out-Null
    try {
        foreach ($entry in Get-ChildItem -LiteralPath $source -Force) {
            Copy-Item -LiteralPath $entry.FullName -Destination $stage -Recurse -ErrorAction Stop
        }
        [IO.Directory]::Move($stage, $target)
        Write-Output "Installed Design Team at $target"
    } finally {
        if (Test-Path -LiteralPath $stage) {
            $resolved = (Resolve-Path -LiteralPath $stage).Path
            if ((Split-Path -Parent $resolved) -eq $parent -and $resolved -eq $stage) {
                Remove-Item -LiteralPath $resolved -Recurse -Force
            }
        }
    }
} elseif ($InstallAllSkills -and (Test-Path -LiteralPath $target)) {
    Write-Output "Skipped ${target}: already exists (version not checked)"
}
if ($InstallAllSkills -and $PSCmdlet.ShouldProcess((Split-Path -Parent $target), 'Install pinned upstream skills')) {
    & $python.Executable @pythonArguments (Join-Path $PSScriptRoot 'install-upstream.py') $target
    if ($LASTEXITCODE -ne 0) { throw 'Upstream installation failed. Existing skills were not replaced.' }
}
