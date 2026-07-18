@echo off
title Geprek House Server Manager
echo ========================================================
echo Membuka Aplikasi Server Geprek House...
echo ========================================================

if not exist "venv\Scripts\activate.bat" (
    echo Membuat virtual environment baru...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo Memastikan modul ter-install...
pip install flask werkzeug --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org >nul 2>&1

set PYTHONIOENCODING=utf-8

:: Jalankan pythonw agar layar hitam terminal hilang (GUI only)
start pythonw app.py
exit
