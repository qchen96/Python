#!/bin/sh
# Compile the Java area programs into java/out  (needs JDK 17 or newer)
cd "$(dirname "$0")" && mkdir -p out && javac -d out src/*.java && \n  echo "Built. From the areaServer folder run:  java -cp java/out AreaServer   or   java -cp java/out AreaClient"
