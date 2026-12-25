# LogSentry – Python Authentication Log Analyzer

**A beginner cybersecurity project for analyzing authentication logs and identifying suspicious login activity.**

## Project Overview

LogSentry is a Python-based defensive security tool that analyzes fictional authentication logs. It identifies successful and failed login attempts, extracts usernames and IP addresses, and reports malformed log entries.

## Features

- Authentication log parsing
- Regular expression pattern matching
- Successful and failed login statistics
- Malformed log detection
- Command-line file input
- Error handling for missing files

## Technologies

- Python 3 – Main programming language.

- Anaconda – Python environment and package management.

- Anaconda Navigator – Managing Python environments and launching development tools.

- Regular Expressions (re) – Matching and extracting authentication log information.

- Argparse – Handling command-line arguments.

- Git – Version control.

- GitHub – Hosting and managing the project repository.

## Project Structure

```text
Yahya-LogSentry-Cybersecurity/
├── logsentry.py
├── sample_auth.log
├── README.md
└── tests/
```

## Installation

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project folder.

## Usage

Run:

```bash
python logsentry.py sample_auth.log
```

## Example Analysis

The tool reports:

- Total valid log entries
- Successful login attempts
- Failed login attempts
- Malformed entries

## Security and Privacy

This project uses fictional sample data for educational purposes. It is designed for defensive log analysis and does not attempt to access real accounts or systems.

## Future Improvements

- Validate IP addresses and timestamps.
- Detect repeated failed login attempts.
- Export reports to CSV.
- Add automated unit tests.
- Improve error reporting.

## Author

Yahya Hilo

GitHub: https://github.com/yahyahilo123-stack

---

*Educational cybersecurity portfolio project.*
