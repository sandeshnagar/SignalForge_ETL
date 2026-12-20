# SignalForge ETL

A Python-based ETL (Extract, Transform, Load) pipeline.

## Features
- Extracts JSON data from a public API.
- Cleans and transforms structured records.
- Exports processed data to CSV.
- Stores processed data in SQLite.
- Includes automated tests using pytest.

## Installation

```bash
pip install -r requirements.txt
```

## Run the pipeline

```bash
python src/pipeline.py
```

## Run tests

```bash
pytest -q
```

## Output

The pipeline creates:
- output/posts.csv
- output/signalforge.db
