@echo off
rem Daily feed run (Windows Task Scheduler, 21:00). No AI, no tokens.
rem Full output of the last run: tools\feeds_last_run.txt; one line per run: tools\feeds_runs.log
cd /d "D:\Claude_Veille"
"C:\Users\NEIL\anaconda3\python.exe" -X utf8 tools\fetch_feeds.py > tools\feeds_last_run.txt 2>&1
