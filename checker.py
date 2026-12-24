import requests

url = "https://example.com"

try:
    response = requests.get(url, timeout=10)
    seconds = round(response.elapsed.total_seconds(), 2)
    print(url, response.status_code, seconds, "seconds")
except requests.exceptions.RequestException:
    print(url, "DOWN")