<#
Baut app/static/css/app.css aus tailwind/input.css mit der Tailwind-Standalone-CLI
(keine Node-Installation nötig). Nach Änderungen an Templates oder tailwind/input.css
ausführen — oder mit -Watch im Hintergrund laufen lassen.

Die Version ist gepinnt und muss mit TAILWIND_VERSION im Dockerfile und in
.github/workflows/ci.yml übereinstimmen.
#>
param(
    [switch]$Watch
)

$ErrorActionPreference = "Stop"

$version = "4.3.2"
$repoRoot = Split-Path -Parent $PSScriptRoot
$binDir = Join-Path $PSScriptRoot "bin"
$exe = Join-Path $binDir "tailwindcss-$version.exe"

if (-not (Test-Path $exe)) {
    New-Item -ItemType Directory -Force $binDir | Out-Null
    $url = "https://github.com/tailwindlabs/tailwindcss/releases/download/v$version/tailwindcss-windows-x64.exe"
    Write-Host "Lade Tailwind CLI v$version herunter..."
    Invoke-WebRequest -Uri $url -OutFile $exe
}

$inputCss = Join-Path $repoRoot "tailwind\input.css"
$outputCss = Join-Path $repoRoot "app\static\css\app.css"

$args = @("-i", $inputCss, "-o", $outputCss, "--minify")
if ($Watch) { $args += "--watch" }

& $exe @args
Write-Host "OK: $outputCss"
