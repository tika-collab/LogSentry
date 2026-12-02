
import re
from collections import defaultdict

# ==========================================
# LOGSENTRY - BRUTE-FORCE LOGIN DETECTOR
# ==========================================

# Regex pattern for authentication logs
pattern = (
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"username=(?P<username>\w+) "
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"status=(?P<status>SUCCESS|FAILED)"
)

# Store extracted login records
parsed_logs = []

# Count malformed lines
malformed_lines = 0

# Count successful and failed logins
successful = 0
failed = 0

# Count failed attempts from each IP address
failed_attempts = defaultdict(int)

# Log file name
log_file = "sample_auth.log"

print("=" * 55)
print("          LOGSENTRY - LOGIN LOG ANALYZER")
print("=" * 55)

try:
    # Open and read the log file line by line
    with open(log_file, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            # Validate the complete log line
            match = re.fullmatch(pattern, line.strip())

            if match:
                # Extract log information
                log_data = match.groupdict()

                # Store extracted data
                parsed_logs.append(log_data)

                # Display extracted information
                print(f"\nLog Record #{len(parsed_logs)}")
                print("Timestamp :", log_data["timestamp"])
                print("Username  :", log_data["username"])
                print("IP Address:", log_data["ip"])
                print("Status    :", log_data["status"])
                print("-" * 40)

                # Count login results
                if log_data["status"] == "SUCCESS":
                    successful += 1

                elif log_data["status"] == "FAILED":
                    failed += 1

                    # Count failed attempts by IP address
                    failed_attempts[log_data["ip"]] += 1

            else:
                malformed_lines += 1
                print(f"Invalid log format at line {line_number}")

    # ==========================================
    # LOGIN SUMMARY
    # ==========================================

    print("\n" + "=" * 55)
    print("                  LOG SUMMARY")
    print("=" * 55)

    print("Total valid logs      :", len(parsed_logs))
    print("Malformed lines       :", malformed_lines)
    print("Successful logins     :", successful)
    print("Failed logins         :", failed)

    # ==========================================
    # BRUTE-FORCE DETECTION
    # ==========================================

    print("\n" + "=" * 55)
    print("              BRUTE-FORCE CHECK")
    print("=" * 55)

    threshold = 5
    suspicious_found = False

    for ip, count in failed_attempts.items():

        if count >= threshold:
            suspicious_found = True

            print(
                f"WARNING: {ip} has {count} "
                "failed login attempts!"
            )

    if not suspicious_found:
        print("No IP addresses reached the alert threshold.")

    # ==========================================
    # FINAL RESULT
    # ==========================================

    print("\n" + "=" * 55)
    print("                 ANALYSIS COMPLETE")
    print("=" * 55)

except FileNotFoundError:
    print(f"ERROR: The file '{log_file}' was not found.")
    print("Please check that sample_auth.log is in the project folder.")

except PermissionError:
    print(f"ERROR: Permission denied when reading '{log_file}'.")
