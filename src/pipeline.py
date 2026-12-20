import json
import csv
import sqlite3
from urllib.request import urlopen
from pathlib import Path

API_URL = "https://jsonplaceholder.typicode.com/posts"

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def extract_data():
    """Extract data from a public API."""
    with urlopen(API_URL, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, list):
        raise ValueError("Invalid API response")

    return data


def transform_data(records):
    """Clean and structure extracted records."""
    cleaned = []

    for record in records:
        title = str(record.get("title", "")).strip()
        body = str(record.get("body", "")).strip()

        if not title:
            continue

        cleaned.append({
            "id": int(record["id"]),
            "user_id": int(record["userId"]),
            "title": title,
            "body": body
        })

    return cleaned


def load_csv(records):
    """Save processed records into CSV."""
    file_path = OUTPUT_DIR / "posts.csv"

    if not records:
        return file_path

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)

    return file_path


def load_database(records):
    """Save processed records into SQLite."""
    db_path = OUTPUT_DIR / "signalforge.db"

    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                title TEXT,
                body TEXT
            )
        """)

        connection.executemany("""
            INSERT OR REPLACE INTO posts
            (id, user_id, title, body)
            VALUES (:id, :user_id, :title, :body)
        """, records)

    return db_path


def run_pipeline():
    print("Starting SignalForge ETL...")

    raw_data = extract_data()
    print(f"Extracted {len(raw_data)} records")

    processed_data = transform_data(raw_data)
    print(f"Transformed {len(processed_data)} records")

    csv_file = load_csv(processed_data)
    db_file = load_database(processed_data)

    print(f"CSV saved: {csv_file}")
    print(f"Database saved: {db_file}")
    print("ETL pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
