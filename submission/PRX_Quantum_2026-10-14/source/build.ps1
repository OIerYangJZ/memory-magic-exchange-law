param([string]$PdfLaTeX = 'pdflatex', [string]$XeLaTeX = 'xelatex')
$ErrorActionPreference = 'Stop'
$submissionRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$manuscriptDir = Join-Path $PSScriptRoot 'manuscript'
$letterDir = Join-Path $PSScriptRoot 'cover_letter'
$uploadDir = Join-Path $submissionRoot 'upload'
$buildJobs = @(
    @{ Directory = $manuscriptDir; Target = 'main.tex' },
    @{ Directory = $manuscriptDir; Target = 'supplement.tex' },
    @{ Directory = $manuscriptDir; Target = 'main.tex' },
    @{ Directory = $manuscriptDir; Target = 'supplement.tex' },
    @{ Directory = $manuscriptDir; Target = 'main.tex' },
    @{ Directory = $letterDir; Target = 'cover_letter.tex' },
    @{ Directory = $letterDir; Target = 'cover_letter.tex' }
)
foreach ($buildJob in $buildJobs) {
    Push-Location -LiteralPath $buildJob.Directory
    try {
        $jobTeXEngine = if ($buildJob.Directory -eq $letterDir) { $XeLaTeX } else { $PdfLaTeX }
        & $jobTeXEngine -interaction=nonstopmode -halt-on-error $buildJob.Target | Out-Null
        if ($LASTEXITCODE -ne 0) { throw ('Build failed: ' + $buildJob.Target) }
    } finally { Pop-Location }
}
foreach ($logFile in @((Join-Path $manuscriptDir 'main.log'), (Join-Path $manuscriptDir 'supplement.log'), (Join-Path $letterDir 'cover_letter.log'))) {
    if (Select-String -LiteralPath $logFile -Pattern 'undefined|multiply defined|Overfull' -Quiet) {
        throw ('Inspect unresolved references or layout in ' + $logFile)
    }
}
New-Item -ItemType Directory -Path $uploadDir -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $manuscriptDir 'main.pdf') -Destination (Join-Path $uploadDir 'main.pdf')
Copy-Item -LiteralPath (Join-Path $manuscriptDir 'supplement.pdf') -Destination (Join-Path $uploadDir 'supplement.pdf')
Copy-Item -LiteralPath (Join-Path $letterDir 'cover_letter.pdf') -Destination (Join-Path $uploadDir 'cover_letter.pdf')
Write-Output 'PDF builds passed. Refresh abstract fields, hashes, validation and source ZIP after source edits.'

