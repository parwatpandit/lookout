import csv
import heapq
import json
import os
import time
from datetime import datetime, timezone

import requests


class Check:
    def __init__(self, name, status, code="", seconds=""):
        self.time = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.name = name
        self.status = status
        self.code = code
        self.seconds = seconds

    def is_up(self):
        return self.status == "UP"

    def to_row(self):
        return [self.time, self.name, self.status, self.code, self.seconds]


class Website:
    def __init__(self, name, url, every):
        self.name = name
        self.url = url
        self.every = every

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
    return [Website(item["name"], item["url"], item["every"]) for item in data]


def save_checks(checks):
    file_exists = os.path.exists("results.csv")
    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["time", "name", "status", "code", "seconds"])
        for check in checks:
            writer.writerow(check.to_row())


def main():
    queue = []
    for number, website in enumerate(load_websites()):
        heapq.heappush(queue, (time.time(), number, website))

    while queue:
        due, number, website = heapq.heappop(queue)
        wait = due - time.time()
        if wait > 0:
            time.sleep(wait)

        check = website.check()
        print(check.time, check.name, check.status, check.code, check.seconds)
        if not check.is_up():
            print("ALERT", check.name)
        save_checks([check])

        next_due = time.time() + website.every
        heapq.heappush(queue, (next_due, number, website))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Lookout stopped")