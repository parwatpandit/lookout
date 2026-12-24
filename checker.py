import csv
import json
import os
from datetime import datetime, timezone

import requests

with open("websites.json") as file:
    websites = json.load(file)

file_exists = os.path.exists("results.csv")

with open("results.csv", "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow(["time", "name", "status", "code", "seconds"])

    for website in websites:
        name = website["name"]
        url = website["url"]
        time = datetime.now(timezone.utc).isoformat(timespec="seconds")

        try:
            response = requests.get(url, timeout=10)
            code = response.status_code
            seconds = round(response.elapsed.total_seconds(), 2)

            if code < 400:
                status = "UP"
            else:
                status = "PROBLEM"
        except requests.exceptions.RequestException:
            status = "DOWN"
            code = ""
            seconds = ""

        print(name, status, code, seconds)
        writer.writerow([time, name, status, code, seconds])