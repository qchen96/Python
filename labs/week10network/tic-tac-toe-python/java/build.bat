@echo off
rem Compile the Java server and client into java\out  (needs JDK 17 or newer)
rem setlocal: when this script ends, you are back in the folder you started in
setlocal
cd /d "%~dp0"
if not exist out mkdir out
javac -d out src\*.java && echo Built. From the project folder run:  java -cp java/out TicTacToeServer   or   java -cp java/out TicTacToeClient
