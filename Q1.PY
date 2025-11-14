import requests
import json
import numpy as np

try:
    with open('api.text', 'r') as fh:
        endpoint = fh.read().strip()
        print(f"Endpoint: {endpoint}")
except FileNotFoundError:
    print("Error: 'api.text' file not found.")
    exit()

try:
    resp = requests.get(endpoint)
    print(f"HTTP Status: {resp.status_code}")
except requests.exceptions.RequestException as err:
    print(f"Request failed: {err}")
    exit()

if resp.status_code != 200:
    print(f"HTTP error {resp.status_code}: {resp.text}")
    exit()

try:
    data = resp.json()
except json.JSONDecodeError:
    print("Error: Response is not valid JSON.")
    exit()

meta = data.get("info", {})
status = data.get("status")

print(f"Metadata: {meta}")
print(f"Status: {status}")

if status != "success":
    reason = data.get("reason", "Unknown error")
    print(f"Failure reason: {reason}")
    exit()

if "data" not in data:
    print("No match data found.")
    exit()

print("Match data retrieved successfully.\n")

matches = data.get("data", [])

for m in matches:
    print("=================================")
    print(f"Match: {m.get('name', 'N/A')}")
    print(f"Status: {m.get('status', 'N/A')}")
    print(f"Venue: {m.get('venue', 'N/A')}")
    print(f"Date: {m.get('date', 'N/A')}")

    scores = m.get("score", [])
    if scores:
        for sc in scores:
            print("    ----------------------------")
            print(f"    Inning: {sc.get('inning', 'N/A')}")
            print(f"    Runs: {sc.get('r', 'N/A')}")
            print(f"    Wickets: {sc.get('w', 'N/A')}")
            print(f"    Overs: {sc.get('o', 'N/A')}")
    else:
        print("    No score data available.")
              
