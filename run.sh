#!/bin/bash
export DISPLAY=:0
export XAUTHORITY=/home/admin/.Xauthority
/bin/sleep 120
sudo /usr/bin/python3 /home/admin/Documents/tv.py >> /home/admin/Documents/mycronlog.txt 2>&1
