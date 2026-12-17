@echo off
setlocal
set "PY=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
if not exist "%PY%" set "PY=D:\python\python.exe"

"%PY%" -m unittest discover -s tests -t . -v
exit /b %ERRORLEVEL%
