@echo off
setlocal
chcp 65001 >nul
set "PYTHONUTF8=1"
where py >nul 2>&1
if errorlevel 1 goto usepython
py -3 "%~dp0film.py" %*
goto finish
:usepython
python "%~dp0film.py" %*
:finish
if errorlevel 1 echo Please check Python 3.9+, FFmpeg and FFprobe.
pause
