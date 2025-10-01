"""
OUI DB maintenance script for AirSight
MIT License
Developer note: This application is intended for authorized site surveys, asset inventory, and education. Do not use it to target or compromise systems you do not own or do not have explicit written permission to assess. The authors are not responsible for misuse.
"""
import json
import csv
import sys

def update_oui(csv_path, json_path):
    db = {}
    with open(csv_path, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 2:
                oui = row[0].replace(":", "").upper()[:6]
                vendor = row[1]
                db[oui] = vendor
    with open(json_path, "w") as f:
        json.dump(db, f, indent=2)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python update_oui.py <input.csv> <output.json>")
        sys.exit(1)
    update_oui(sys.argv[1], sys.argv[2])
