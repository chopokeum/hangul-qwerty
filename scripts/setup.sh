#!/bin/bash

set -e

SCRIPTS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPTS_DIR/.." && pwd)"
cd "$PROJECT_DIR"

VENV_DIR="$PROJECT_DIR/.venv"
VENV_PYTHON="$VENV_DIR/bin/python"

echo "======================================="
echo " Python Project Setup"
echo "======================================="

# Pyenv 설치 확인
if ! command -v pyenv >/dev/null 2>&1; then
    echo "[ERROR] pyenv is not installed."
    exit 1
fi

# Python 버전 설정 확인
if [ ! -f "$PROJECT_DIR/.python-version" ]; then
    echo "[ERROR] .python-version file not found."
    exit 1
fi

# Python 버전 확인
PYTHON_VERSION="$(pyenv local)"
echo "[INFO] Python version: $PYTHON_VERSION"

# Python 설치 확인
if ! pyenv prefix "$PYTHON_VERSION" >/dev/null 2>&1; then
    echo "[INFO] Python $PYTHON_VERSION is not installed. Installing..."
    if ! pyenv install --skip-existing "$PYTHON_VERSION"; then
        echo "[ERROR] Failed to install Python $PYTHON_VERSION."
        exit 1
    fi
fi

# 가상환경 생성
if [ ! -d "$VENV_DIR" ]; then
    echo "[INFO] Creating virtual environment..."
    pyenv exec python -m venv "$VENV_DIR"
else
    echo "[INFO] Virtual environment already exists."
fi

if [ ! -x "$VENV_PYTHON" ]; then
    echo "[ERROR] Virtual environment is broken: $VENV_PYTHON not found. Delete .venv and retry."
    exit 1
fi

# pip 업데이트
echo "[INFO] Updating pip..."
"$VENV_PYTHON" -m pip install --upgrade pip

# 패키지 설치
if [ -f "$PROJECT_DIR/requirements.txt" ]; then
    echo "[INFO] Installing requirements..."
    "$VENV_PYTHON" -m pip install -r "$PROJECT_DIR/requirements.txt"
fi

echo "======================================="
echo "[INFO] Setup completed successfully."
echo "======================================="