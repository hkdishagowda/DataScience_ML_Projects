param(
    [Parameter(Mandatory=$true)]
    [ValidateSet('minor_student_performance','minor_iris_classification','major_ai_translator_voice','major_ai_mcq_assistant')]
    [string]$Project
)

$ErrorActionPreference = 'Stop'
$projectDir = Join-Path $PSScriptRoot $Project
$venvPython = Join-Path $projectDir '.venv\Scripts\python.exe'
$requirements = Join-Path $projectDir 'requirements.txt'
$stamp = Join-Path $projectDir '.requirements.sha256'

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw 'Python Launcher was not found. Install stable Python 3.13, then reopen PowerShell.'
}
& py -3.13 --version *> $null
if ($LASTEXITCODE -ne 0) {
    throw 'Stable Python 3.13 was not found. Install it from https://www.python.org/downloads/release/python-31317/ and rerun this command.'
}

if (-not (Test-Path -LiteralPath $venvPython)) {
    & py -3.13 -m venv (Join-Path $projectDir '.venv')
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the project virtual environment.' }
}

$hash = (Get-FileHash -LiteralPath $requirements -Algorithm SHA256).Hash
$oldHash = if (Test-Path -LiteralPath $stamp) { (Get-Content -LiteralPath $stamp -Raw).Trim() } else { '' }
if ($hash -ne $oldHash) {
    & $venvPython -m pip install -r $requirements
    if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed. Check the internet connection and retry.' }
    Set-Content -LiteralPath $stamp -Value $hash -NoNewline
}

Push-Location $projectDir
try {
    & $venvPython -m streamlit run app.py
    if ($LASTEXITCODE -ne 0) { throw 'The Streamlit app stopped with an error.' }
}
finally {
    Pop-Location
}
