#Requires -Version 5.1

$ErrorActionPreference = "Stop"

$ScriptsDir = $PSScriptRoot
$ProjectDir = (Resolve-Path (Join-Path $ScriptsDir "..")).Path
Set-Location $ProjectDir

$VenvDir = Join-Path $ProjectDir ".venv"
$VenvPython = Join-Path $VenvDir "Scripts\python.exe"

function Stop-WithError([string]$Message) {
    Write-Host "[ERROR] $Message"
    exit 1
}

function Invoke-Checked {
    & $args[0] $args[1..($args.Length - 1)]
    if ($LASTEXITCODE -ne 0) {
        Stop-WithError "Command failed (exit $LASTEXITCODE): $($args -join ' ')"
    }
}

Write-Host "======================================="
Write-Host " Python Project Setup"
Write-Host "======================================="

# Pyenv 설치 확인
if (-not (Get-Command pyenv -ErrorAction SilentlyContinue)) {
    Stop-WithError "pyenv is not installed. (https://github.com/pyenv-win/pyenv-win)"
}

# Python 버전 설정 확인
if (-not (Test-Path (Join-Path $ProjectDir ".python-version"))) {
    Stop-WithError ".python-version file not found."
}

# Python 버전 확인
$PythonVersion = (& pyenv version-name 2>$null | Select-Object -First 1)
if ($PythonVersion) { $PythonVersion = $PythonVersion.Trim() }
if (-not $PythonVersion) {
    Stop-WithError "Could not determine Python version from pyenv."
}

Write-Host "[INFO] Python version: $PythonVersion"

# Python 설치 확인
$Installed = @(& pyenv versions --bare 2>$null | ForEach-Object { $_.Trim() })
if ($Installed -notcontains $PythonVersion) {
    Write-Host "[ERROR] Python $PythonVersion is not installed."
    Write-Host "[INFO] Run: pyenv install $PythonVersion"
    exit 1
}

# 가상환경 생성
if (-not (Test-Path $VenvDir)) {
    Write-Host "[INFO] Creating virtual environment..."
    Invoke-Checked pyenv exec python -m venv $VenvDir
} else {
    Write-Host "[INFO] Virtual environment already exists."
}

if (-not (Test-Path $VenvPython)) {
    Stop-WithError "Virtual environment is broken: $VenvPython not found. Delete .venv and retry."
}

# pip 업데이트
Write-Host "[INFO] Updating pip..."
Invoke-Checked $VenvPython -m pip install --upgrade pip

# 패키지 설치
$Requirements = Join-Path $ProjectDir "requirements.txt"
if (Test-Path $Requirements) {
    Write-Host "[INFO] Installing requirements..."
    Invoke-Checked $VenvPython -m pip install -r $Requirements
}

Write-Host "======================================="
Write-Host "[INFO] Setup completed successfully."
Write-Host "======================================="
