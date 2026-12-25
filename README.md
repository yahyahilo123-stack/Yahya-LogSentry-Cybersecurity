LogSentry – Authentication Log Parser

Project Overview

LogSentry is a beginner-friendly Python cybersecurity project that analyzes fictional authentication log files.

The program reads log entries, extracts important information, identifies successful and failed login attempts, and detects malformed entries.

Project Objectives

- Read authentication log files using Python.
- Extract timestamps, usernames, IP addresses, and login statuses.
- Use regular expressions (Regex).
- Store parsed records in Python dictionaries.
- Count successful and failed login attempts.
- Detect malformed log entries without crashing.

Technologies Used

- Python
- Regular Expressions (Regex)
- Argparse
- Anaconda Prompt

Project Files

File| Description
README.md| Project documentation
logsentry.py| Python log parser
sample_auth.log| Fictional authentication log dataset

How to Run

Open Anaconda Prompt and navigate to the project directory:

cd %USERPROFILE%\Desktop\SkillMe_Week1

Run the program:

python logsentry.py

To analyze another log file:

python logsentry.py another_log_file.log

Test Results

The local test produced the following results:

Metric| Result
Valid parsed lines| 55
Successful logins| 27
Failed logins| 28
Malformed lines| 2
Total lines read| 57

Learning Outcomes

Through this project, I practiced:

- Python file handling
- Regular expressions
- Data extraction
- Python dictionaries
- Error handling
- Command-line arguments
- Basic authentication log analysis

Ethical and Legal Notice

This project uses fictional sample authentication logs for educational and defensive cybersecurity practice.

Never scan, access, or attack systems without explicit permission.

Always follow applicable laws and ethical cybersecurity practices.

Author

Yahya Hilo
