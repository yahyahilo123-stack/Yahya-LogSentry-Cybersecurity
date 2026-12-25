import argparse
import re

# Example format:
# 2026-12-24 08:15:30 username=alex ip=192.168.1.10 status=SUCCESS
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"username=(?P<username>[A-Za-z0-9_.-]+) "
    r"ip=(?P<ip>(?:\d{1,3}\.){3}\d{1,3}) "
    r"status=(?P<status>SUCCESS|FAILED)$"
)

def parse_log_file(file_path):
    parsed_logs = []
    malformed_count = 0

    with open(file_path, "r", encoding="utf-8") as log_file:
        for line_number, raw_line in enumerate(log_file, start=1):
            line = raw_line.strip()
            if not line:
                malformed_count += 1
                print(f"Skipping empty/malformed line {line_number}")
                continue

            print(f"Reading: {line}")
            match = LOG_PATTERN.match(line)

            if match:
                parsed_logs.append(match.groupdict())
            else:
                malformed_count += 1
                print(f"Skipping malformed line {line_number}")

    return parsed_logs, malformed_count

def main():
    parser = argparse.ArgumentParser(
        description="Parse fictional authentication logs for a defensive practice project."
    )
    parser.add_argument(
        "log_file",
        nargs="?",
        default="sample_auth.log",
        help="Path to the authentication log file (default: sample_auth.log)"
    )
    args = parser.parse_args()

    try:
        parsed_logs, malformed_count = parse_log_file(args.log_file)
    except FileNotFoundError:
        print(f"Error: file not found: {args.log_file}")
        raise SystemExit(1)

    successful = sum(entry["status"] == "SUCCESS" for entry in parsed_logs)
    failed = sum(entry["status"] == "FAILED" for entry in parsed_logs)

    print("\n--- Log Summary ---")
    print(f"Valid parsed lines: {len(parsed_logs)}")
    print(f"Successful logins:  {successful}")
    print(f"Failed logins:      {failed}")
    print(f"Malformed lines:    {malformed_count}")
    print(f"Total lines read:   {len(parsed_logs) + malformed_count}")

if __name__ == "__main__":
    main()

