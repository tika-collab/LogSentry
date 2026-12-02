# LogSentry
Python-based authentication log analyzer and brute-force login detector.

# LogSentry: Brute-Force Login Detector

## Project Overview
LogSentry is a beginner-level Python cybersecurity project that reads and analyzes login log files. It extracts important information such as timestamps, usernames, IP addresses, and login results.

It also counts successful and failed login attempts and identifies IP addresses with repeated failed login attempts.

## Objectives
- Read authentication logs line by line.
- Extract timestamps, usernames, IP addresses, and login status.
- Count successful and failed login attempts.
- Detect malformed log records without crashing.
- Identify IP addresses with five or more failed login attempts.

## Technologies Used
- Python 3
- Regular Expressions (Regex)
- Dictionaries and Lists
- File Handling

## Project Structure
LogSentry/
├── sample_auth.log
├── generate_logs.py
├── logsentry.py
└── README.md

## How to Run

1. Install Python 3.
2. Open the project folder in a terminal.
3. Generate sample logs:

python generate_logs.py


4. Run LogSentry:

python logsentry.py


## Sample Log Format

2026-12-02 09:00:01 username=admin ip=192.168.1.10 status=SUCCESS
2026-12-02 09:01:01 username=john ip=192.168.1.11 status=FAILED


## Security Note

This project uses generated sample login records with fictional usernames and private IP addresses. It is intended for educational purposes only. Analyze only logs from systems you own or have permission to access.

## Learning Outcomes

Through this project, I learned basic log analysis, Python file handling, regular expressions, data extraction, and identifying suspicious login patterns.