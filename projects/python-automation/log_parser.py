"""
Python Log Parser - SOC Automation Starter
Parses CSV/JSON logs, identifies anomalies, prints alerts.
"""

import csv
import json

# Example: parse CSV log
def parse_csv(file_path):
    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if int(row.get('status_code', 0)) >= 400:
                print(f"ALERT: {row}")

# Example: parse JSON log
def parse_json(file_path):
    with open(file_path) as jsonfile:
        data = json.load(jsonfile)
        for entry in data:
            if entry.get('error', False):
                print(f"ALERT: {entry}")

if __name__ == "__main__":
    print("Sample log parser. Add your own logs to test.")
