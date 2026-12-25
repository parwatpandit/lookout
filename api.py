import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, HttpUrl

import database

app = FastAPI()


class NewWebsite(BaseModel):
    name: str = Field(min_length=1)
    url: HttpUrl
    every: int = Field(default=300, ge=60)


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


@app.post("/websites", status_code=201)
def create_website(website: NewWebsite):
    url = str(website.url).rstrip("/")
    try:
        id = database.add_website(website.name, url, website.every)
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="This website is already added")
    return {"id": id, "name": website.name, "url": url, "every": website.every}


@app.get("/websites/{website_id}/checks")
def list_checks(website_id: int):
    checks = []
    for time, status, code, seconds in database.get_checks(website_id):
        checks.append(
            {"time": time, "status": status, "code": code, "seconds": seconds}
        )
    return checks