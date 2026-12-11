@echo off
if "%1"=="--interpret" (
  shift
  py -3 "%~dp0src\interpreter.py" %*
) else (
  py -3 "%~dp0src\assembler.py" %*
)
