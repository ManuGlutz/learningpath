<#
Initialisiert ein neues Projekt aus diesem Template:
- pyproject.toml: name/description setzen
- CLAUDE.md, AGENTS.md & .github/copilot-instructions.md: Abschnitt "Projekt" (Name, Zweck)
  ausfüllen
- .env aus .env.example erstellen
#>

$ErrorActionPreference = "Stop"

function Read-NonEmpty($prompt) {
    do {
        $value = Read-Host $prompt
    } while ([string]::IsNullOrWhiteSpace($value))
    return $value.Trim()
}

function Update-File($path, $replacements) {
    if (-not (Test-Path $path)) {
        Write-Warning "Datei nicht gefunden: $path"
        return
    }
    $content = [System.IO.File]::ReadAllText($path)
    foreach ($pair in $replacements.GetEnumerator()) {
        $content = $content.Replace($pair.Key, $pair.Value)
    }
    [System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))
    Write-Host "Aktualisiert: $path"
}

Write-Host "== Projekt-Initialisierung ==" -ForegroundColor Cyan

$projectName = Read-NonEmpty "Projektname (z.B. mein-projekt, wird in pyproject.toml verwendet)"
$projectPurpose = Read-NonEmpty "Zweck (1-2 Sätze: was macht die App, für wen?)"
$descEscaped = $projectPurpose.Replace('"', '\"')

Update-File "pyproject.toml" @{
    'name = "project-name"'                      = "name = `"$projectName`""
    'description = "Beschreibung des Projekts"'  = "description = `"$descEscaped`""
}

Update-File "CLAUDE.md" @{
    '<project-name>' = $projectName
    '<eine bis zwei Sätze: was macht die App, für wen?>' = $projectPurpose
}

Update-File "AGENTS.md" @{
    '<project-name>' = $projectName
    '<eine bis zwei Sätze: was macht die App, für wen?>' = $projectPurpose
}

Update-File ".github/copilot-instructions.md" @{
    '<project-name>' = $projectName
    '<eine bis zwei Sätze: was macht die App, für wen?>' = $projectPurpose
}

Update-File "app/main.py" @{
    'FastAPI(title="Project Name")' = "FastAPI(title=`"$projectName`")"
}

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Erstellt: .env (aus .env.example)"
} else {
    Write-Host ".env existiert bereits, wird nicht überschrieben"
}

Write-Host ""
Write-Host "Nächste Schritte:" -ForegroundColor Cyan
Write-Host "- docs/concept.md und docs/process.md mit den fachlichen Anforderungen befüllen"
Write-Host "- .env bei Bedarf anpassen (DATABASE_URL, SECRET_KEY)"
Write-Host "- .\tools\build-css.ps1 (Tailwind-CSS bauen)"
Write-Host "- docker compose up -d"
Write-Host ""

$removeScript = Read-Host "Dieses Init-Skript jetzt löschen? (j/N)"
if ($removeScript -match '^[jJ]') {
    Remove-Item -Path $PSCommandPath -Force
    Write-Host "init.ps1 gelöscht."
}
