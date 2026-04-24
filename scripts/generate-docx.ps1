# Gera docs/documentacao-completa.docx a partir de docs/modelo_final.md (Pandoc).
# Executar da raiz do repositório: pwsh -File scripts/generate-docx.ps1
$ErrorActionPreference = "Stop"
$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$docsDir = Join-Path $repoRoot "docs"
$md = Join-Path $docsDir "modelo_final.md"
$out = Join-Path $docsDir "documentacao-completa.docx"

if (-not (Test-Path $md)) {
    Write-Error "Arquivo nao encontrado: $md"
}

$pandoc = Get-Command pandoc -ErrorAction SilentlyContinue
if (-not $pandoc) {
    Write-Error "Pandoc nao encontrado no PATH. Instale: https://pandoc.org/installing.html"
}

Push-Location $docsDir
try {
    & pandoc "modelo_final.md" -o "documentacao-completa.docx" --standalone
    Write-Host "Gerado: $out"
}
finally {
    Pop-Location
}
