import sqlite3
import pytest

from src.pipeline import (
    transform_data,
    load_csv,
    load_database
)


def sample_data():
    return [
        {
            "id": 1,
            "userId": 10,
            "title": " Test Title ",
            "body": " Test Body "
        },
        {
            "id": 2,
            "userId": 20,
            "title": "",
            "body": "Empty title"
        }
    ]


def test_transform_data():
    result = transform_data(sample_data())

    assert len(result) == 1
    assert result[0]["title"] == "Test Title"
    assert result[0]["body"] == "Test Body"


def test_load_csv(tmp_path, monkeypatch):
    import src.pipeline as pipeline

    monkeypatch.setattr(pipeline, "OUTPUT_DIR", tmp_path)

    records = transform_data(sample_data())
    file_path = load_csv(records)

    assert file_path.exists()


def test_load_database(tmp_path, monkeypatch):
    import src.pipeline as pipeline

    monkeypatch.setattr(pipeline, "OUTPUT_DIR", tmp_path)

    records = transform_data(sample_data())
    db_path = load_database(records)

    assert db_path.exists()

    with sqlite3.connect(db_path) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM posts"
        ).fetchone()[0]

    assert count == 1
