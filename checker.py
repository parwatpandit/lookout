import heapq
import time
from datetime import datetime, timezone

import requests

import database


class Check:
    def __init__(self, name, status, code=None, seconds=None):
        self.time = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.name = name
        self.status = status
        self.code = code
        self.seconds = seconds

    def is_up(self):
        return self.status == "UP"


class Website:
    def __init__(self, name, url, every, id=None):
        self.id = id
        self.name = name
        self.url = url
        self.every = every
        self.was_up = True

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
    websites = []
    for id, name, url, every in database.get_websites():
        websites.append(Website(name, url, every, id))
    return websites


def get_alert(was_up, is_up):
    if was_up and not is_up:
        return "ALERT"
    if not was_up and is_up:
        return "FIXED"
    return None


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

        alert = get_alert(website.was_up, check.is_up())
        if alert:
            print(alert, check.name)
        website.was_up = check.is_up()

        database.save_check(website.id, check.status, check.code, check.seconds)

        next_due = time.time() + website.every
        heapq.heappush(queue, (next_due, number, website))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Lookout stopped")