param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[0-9a-f]{40}$')]
    [string]$Revision
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
python (Join-Path $repo 'tools/era_release.py') install $Revision
exit $LASTEXITCODE
