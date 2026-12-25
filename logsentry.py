
import argparse
import re
import ipaddress
from datetime import datetime

print("LogSentry Authentication Log Analyzer Started!")

# Regular expression for authentication log entries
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
                continue

            match = LOG_PATTERN.match(line)

            if match:
                entry = match.groupdict()

                try:
                    # Validate timestamp
                    datetime.strptime(
                        entry["timestamp"],
                        "%Y-%m-%d %H:%M:%S"
                    )

                    # Validate IPv4 address
                    ipaddress.IPv4Address(entry["ip"])

                    parsed_logs.append(entry)

                except ValueError:
                    malformed_count += 1
                    print(f"Invalid data on line {line_number}")

            else:
                malformed_count += 1
                print(f"Skipping malformed line {line_number}")

    return parsed_logs, malformed_count


def main():

    parser = argparse.ArgumentParser(
        description="Analyze fictional authentication logs."
    )

    parser.add_argument(
        "log_file",
        nargs="?",
        default="sample_auth.log",
        help="Path to the authentication log file"
    )

    args = parser.parse_args()

    try:
        parsed_logs, malformed_count = parse_log_file(
            args.log_file
        )

    except FileNotFoundError:
        print(f"File not found: {args.log_file}")
        raise SystemExit(1)

    successful = sum(
        entry["status"] == "SUCCESS"
        for entry in parsed_logs
    )

    failed = sum(
        entry["status"] == "FAILED"
        for entry in parsed_logs
    )

    print("\n========== LOGSENTRY REPORT ==========")
    print(f"Valid parsed lines: {len(parsed_logs)}")
    print(f"Successful logins: {successful}")
    print(f"Failed logins: {failed}")
    print(f"Malformed lines: {malformed_count}")
    print(
        f"Total lines read: {len(parsed_logs) + malformed_count}"
    )
    print("======================================")

    print("\nLog analysis completed successfully!")


if __name__ == "__main__":
    main()
