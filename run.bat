@echo off
if /I "%~1"=="--interpret" goto interpreter
py -3 "%~dp0src\assembler.py" %*
exit /b %errorlevel%
:interpreter
shift
py -3 "%~dp0src\interpreter.py" %*
exit /b %errorlevel%
