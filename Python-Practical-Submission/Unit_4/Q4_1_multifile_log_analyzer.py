# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
from pathlib import Path
import re

LOG_FILE = Path(__file__).with_name("server.log")
REPORT_FILE = Path(__file__).with_name("report.txt")
AUDIT_FILE = Path(__file__).with_name("audit.txt")

def create_sample_log():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login completed successfully", "Database connection is stable",
        "Disk usage warning threshold reached", "Request processed successfully",
        "Network timeout while contacting service", "Cache refreshed successfully",
        "Authentication error for user account", "Backup completed successfully",
    ]
    with LOG_FILE.open("w", encoding="utf-8") as file:
        for i in range(24):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            level = levels[i % len(levels)]
            file.write(f"{timestamp} {level} {messages[i % len(messages)]}\n")

def analyze():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = file.readlines()
    text = "".join(lines)
    counts = Counter()
    for line in lines:
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match: counts[match.group(1)] += 1
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    common = Counter(words).most_common(5)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(text)}",
        f"INFO: {counts['INFO']}",
        f"WARNING: {counts['WARNING']}",
        f"ERROR: {counts['ERROR']}",
        "Top 5 frequent words:",
    ]
    report.extend(f"{word}: {count}" for word, count in common)
    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")
    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report))
    print(f"\nSaved: {REPORT_FILE.name} and {AUDIT_FILE.name}")

if __name__ == "__main__":
    create_sample_log()
    analyze()
