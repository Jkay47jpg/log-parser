# Log-parser
Made a Python script to parse SSH logs, detect brute-force logins attempts and identify the most targeted accounts.

I built this as a beginner cyber security project to practice python, regular expressions and log analysis.

## What it does 
-It reads a log file line by line 
-Uses a regular expression to pull out the username and IP address from "Failed password" lines 
-Counts failed attempts per IP address and per username
-Flags any IP with 3 or more failed logins as suspicious 
-lists the most targeted accounts 

## How to run it 
1. Make sure Python3 is installed
2. Download 'parse_logs.py' and 'sample.log' into the same folder.
3. open a terminal in that folder and run: Python3 parse_logs.py

 ## Example output 

 203.0.113.7: 4 failed logins - suspicious
192.168.1.50: 3 failed logins - suspicious

Most targeted accounts:
root: 3 failed attempts
admin: 2 failed attempts
test: 1 failed attempts
oracle: 1 failed attempts
john: 1 failed attempts

## About the sample data 
'sample.log' contains made-up log lines using private and documentation IP ranges. It contains no real data.

## What i learned 
Reading and processing files in Python
Writing regular expressions to extract data from text 
Using 'Counter' to count and rank results
How brute-force logins attempts look in logs (many failures from one IP, common usernames like 'root' and 'admin')
Debugging errors and using the terminal

## Ideas for improvement 
Detect an IP that fails several times and then logs in succesfully
Choose the log file from the command line 
Save results to a report file 

## Technologies 
Python3 (standard library only: 're', 'collections')

## License
MIT
