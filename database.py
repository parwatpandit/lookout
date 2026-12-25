import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def connect():
    return psycopg.connect(os.environ["DATABASE_URL"])


def get_websites():
    with connect() as connection:
        return connection.execute(
            "SELECT id, name, url, every FROM websites"
        ).fetchall()


def add_website(name, url, every):
    with connect() as connection:
        row = connection.execute(
            "INSERT INTO websites (name, url, every) VALUES (%s, %s, %s) RETURNING id",
            (name, url, every),
        ).fetchone()
        return row[0]


def save_check(website_id, status, code, seconds):
    with connect() as connection:
        connection.execute(
            "INSERT INTO checks (website_id, status, code, seconds) VALUES (%s, %s, %s, %s)",
            (website_id, status, code, seconds),
        )


def get_checks(website_id):
    with connect() as connection:
        return connection.execute(
            "SELECT time, status, code, seconds FROM checks WHERE website_id = %s ORDER BY time DESC LIMIT 5",
            (website_id,),
        ).fetchall()