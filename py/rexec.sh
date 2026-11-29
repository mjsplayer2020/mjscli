#!/bin/sh
. ./venv/bin/activate
while true
do  
echo "================"
date
python ./riichilab.py 0
echo "================"
echo "Waiting for 60 seconds..."
sleep 60 
done
