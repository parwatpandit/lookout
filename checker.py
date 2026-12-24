# import requests

# websites = [
#     "https://example.com",
#     "https://www.python.org",
#     "https://github.com",
#     "https://github.com/this-page-does-not-exist-12345",
#     "https://this-site-does-not-exist.invalid",
# ]

# for url in websites:
#     try:
#         response = requests.get(url, timeout=10)
#         seconds = round(response.elapsed.total_seconds(), 2)
#         print(url, response.status_code, seconds, "seconds")
#     except requests.exceptions.RequestException:
#         print(url, "DOWN")


import json
import requests

with open("websites.json") as file:
    websites = json.load(file)

for website in websites:
    name = website["name"]
    url = website["url"]

    try:
        response = requests.get(url, timeout=10)
        seconds = round(response.elapsed.total_seconds(), 2)

        if response.status_code < 400:
            status = "UP"
        else:
            status = "PROBLEM"

        print(name, status, response.status_code, seconds, "seconds")
    except requests.exceptions.RequestException:
        print(name, "DOWN")