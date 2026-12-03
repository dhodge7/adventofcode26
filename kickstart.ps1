param(
    [Parameter(Mandatory = $true)]
    [string]$FolderName
)

$ErrorActionPreference = "Stop"

$templatePath = Join-Path $PSScriptRoot "_template"
$targetPath = Join-Path $PSScriptRoot $FolderName

if (-not (Test-Path $templatePath)) {
    Write-Error "Template folder not found at: $templatePath"
    exit 1
}

if (Test-Path $targetPath) {
    Write-Error "Target folder already exists: $targetPath"
    exit 1
}

Copy-Item -Path $templatePath -Destination $targetPath -Recurse

$mainPy = Join-Path $targetPath "src\main.py"
if (Test-Path $mainPy) {
    $content = Get-Content -Path $mainPy -Raw
    $content = $content.Replace("{{FOLDER_NAME}}", $FolderName)
    Set-Content -Path $mainPy -Value $content -NoNewline
}

Write-Host "Created '$FolderName' from template." -ForegroundColor Green
Write-Host "Next steps:"
Write-Host "  cd $FolderName"
Write-Host "  behave"
Write-Host "  py -m src.main"
