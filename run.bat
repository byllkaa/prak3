@echo off
if /I "%~1"=="--interpret" (
  py -3 "%~dp0src\interpreter.py" "%~2" "%~3" "%~4" "%~5"
) else (
  py -3 "%~dp0src\assembler.py" %*
)
exit /b %errorlevel%
