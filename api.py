from fastapi import FastAPI

import database

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/about")
def about():
    return {
        "name": "Your name",
        "about": "Lookout checks websites and tells you when one goes down.",
    }


@app.get("/websites")
def list_websites():
    websites = []
    for id, name, url, every in database.get_websites():
        websites.append({"id": id, "name": name, "url": url, "every": every})
    return websites


@app.get("/websites/{website_id}/checks")
def list_checks(website_id: int):
    checks = []
    for time, status, code, seconds in database.get_checks(website_id):
        checks.append(
            {"time": time, "status": status, "code": code, "seconds": seconds}
        )
    return checks