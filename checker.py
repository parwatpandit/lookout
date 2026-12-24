import csv
import json
import os
from datetime import datetime, timezone

import requests


class Check:
    def __init__(self, name, status, code="", seconds=""):
        self.time = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.name = name
        self.status = status
        self.code = code
        self.seconds = seconds

    def to_row(self):
        return [self.time, self.name, self.status, self.code, self.seconds]


class Website:
    def __init__(self, name, url):
        self.name = name
        self.url = url

    def check(self):
        try:
            response = requests.get(self.url, timeout=10)
        except requests.exceptions.RequestException:
            return Check(self.name, "DOWN")

        code = response.status_code
        seconds = round(response.elapsed.total_seconds(), 2)
        status = "UP" if code < 400 else "PROBLEM"
        return Check(self.name, status, code, seconds)


def load_websites():
    with open("websites.json") as file:
        data = json.load(file)
    return [Website(item["name"], item["url"]) for item in data]


def save_checks(checks):
    file_exists = os.path.exists("results.csv")
    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["time", "name", "status", "code", "seconds"])
        for check in checks:
            writer.writerow(check.to_row())


def main():
    checks = []
    for website in load_websites():
        check = website.check()
        print(check.name, check.status, check.code, check.seconds)
        checks.append(check)

    save_checks(checks)

    up = sum(1 for check in checks if check.status == "UP")
    print(up, "of", len(checks), "sites are up")


if __name__ == "__main__":
    main()