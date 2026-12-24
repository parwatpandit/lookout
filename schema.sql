CREATE TABLE websites (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    every INTEGER NOT NULL DEFAULT 300
);

CREATE TABLE checks (
    id SERIAL PRIMARY KEY,
    website_id INTEGER NOT NULL REFERENCES websites(id),
    time TIMESTAMPTZ NOT NULL DEFAULT now(),
    status TEXT NOT NULL,
    code INTEGER,
    seconds REAL
);