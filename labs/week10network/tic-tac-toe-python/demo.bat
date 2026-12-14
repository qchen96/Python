@echo off
rem Windows demo: opens a server window and two client windows.
rem   demo.bat              Python server, Python client vs Java client
rem   demo.bat java         Java server instead
cd /d "%~dp0"
call java\build.bat >nul || (echo Java build failed & exit /b 1)
if /i "%1"=="java" (
  start "TTT server (Java)" cmd /k java -cp java\out TicTacToeServer
) else (
  start "TTT server (Python)" cmd /k python python\server.py
)
timeout /t 2 >nul
start "Player 1 (Python client)" cmd /k python python\client.py --name Alice
timeout /t 2 >nul
start "Player 2 (Java client)" cmd /k java -cp java\out TicTacToeClient --name Bob
