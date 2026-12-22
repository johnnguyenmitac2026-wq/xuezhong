@echo off
setlocal
cd /d "%~dp0"
title xuezhongwen - Windows Desktop Test
chcp 65001 >nul

if not exist "main.py" (
  echo [ERROR] Khong tim thay main.py trong thu muc nay.
  echo Hay copy file BAT nay vao cung thu muc voi main.py va requirements-desktop.txt.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Tao moi truong Python ao...
  py -3.13 -m venv .venv
  if errorlevel 1 (
    echo [ERROR] Chua co Python 3.11 hoac Python Launcher.
    echo Cai Python 3.11 tu https://www.python.org/downloads/ va chon Add Python to PATH.
    pause
    exit /b 1
  )
  echo [2/3] Cai thu vien lan dau...
  ".venv\Scripts\python.exe" -m pip install --upgrade pip
  if errorlevel 1 goto :install_error
  if exist "requirements-desktop.txt" (
    ".venv\Scripts\python.exe" -m pip install -r requirements-desktop.txt
  ) else (
    ".venv\Scripts\python.exe" -m pip install kivy==2.3.1 openpyxl==3.1.5
  )
  if errorlevel 1 goto :install_error
)

echo [3/3] Khoi dong xuezhongwen...
".venv\Scripts\python.exe" main.py
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" (
  echo.
  echo [ERROR] Ung dung thoat voi ma loi %RESULT%.
  echo Hay chup/chep thong bao loi o cua so nay de kiem tra.
) else (
  echo Da dong ung dung.
)
pause
exit /b %RESULT%

:install_error
echo.
echo [ERROR] Cai thu vien that bai. Kiem tra Internet va phien ban Python.
pause
exit /b 1
