#!/bin/sh
# Compile the Java server and client into java/out  (needs JDK 17 or newer)
cd "$(dirname "$0")" && mkdir -p out && javac -d out src/*.java && \
  echo "Built. Run:  java -cp out TicTacToeServer   or   java -cp out TicTacToeClient"
