from collections import Counter
import re
from pathlib import Path

def extract_ip(line):
    match = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)
    return match.group(0) if match else None

def analyze_logs(folder="logs"):
    folder = Path(folder)
    fails = Counter()

    for file in folder.glob("*.log"):
        for line in file.read_text().splitlines():
            ip = extract_ip(line)
            if ip and "FAIL" in line:
                fails[ip] += 1

    return fails
