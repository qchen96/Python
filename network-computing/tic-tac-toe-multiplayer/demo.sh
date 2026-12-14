#!/bin/sh
# macOS/Linux demo: server and a Java bot run in the background, and YOU play
# in this terminal with the Python client. (The bot connects first, so it is X.)
#   ./demo.sh            Python server
#   ./demo.sh java       Java server
cd "$(dirname "$0")"
sh java/build.sh >/dev/null || { echo "Java build failed"; exit 1; }
if [ "$1" = "java" ]; then
  java -cp java/out TicTacToeServer >/dev/null &
else
  python3 python/server.py 2>/dev/null &
fi
SERVER=$!
trap 'kill $SERVER 2>/dev/null' EXIT
sleep 2
java -cp java/out TicTacToeClient --host 127.0.0.1 --name JavaBot --bot --delay 1 >/dev/null &
sleep 1
python3 python/client.py --host 127.0.0.1 --name You
