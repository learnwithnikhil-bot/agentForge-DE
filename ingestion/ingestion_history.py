import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "metadata"
    / "ingestion_history.db"
)

HISTORY_COLUMNS = (
    "run_id",
    "dataset",
    "status",
    "source_file",
    "source_path",
    "file_size_bytes",
    "total_records",
    "accepted_records",
    "rejected_records",
    "total_batches",
    "batch_size",
    "started_at",
    "completed_at",
    "duration_seconds",
    "throughput_records_per_second",
    "acceptance_rate",
    "rejection_rate",
    "quarantine_file"
)


def initialize_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS ingestion_runs (
                    run_id TEXT PRIMARY KEY NOT NULL,
                    dataset TEXT NOT NULL,
                    status TEXT NOT NULL,
                    source_file TEXT,
                    source_path TEXT,
                    file_size_bytes INTEGER,
                    total_records INTEGER,
                    accepted_records INTEGER,
                    rejected_records INTEGER,
                    total_batches INTEGER,
                    batch_size INTEGER,
                    started_at TEXT,
                    completed_at TEXT,
                    duration_seconds REAL,
                    throughput_records_per_second REAL,
                    acceptance_rate REAL,
                    rejection_rate REAL,
                    quarantine_file TEXT
                )
            """)


def save_ingestion_run(result):

    initialize_database()

    columns = ", ".join(HISTORY_COLUMNS)

    placeholders = ", ".join(
        ["?"] * len(HISTORY_COLUMNS)
    )

    values = tuple(
        result.get(column)
        for column in HISTORY_COLUMNS
    )

    with closing(sqlite3.connect(DB_PATH)) as connection:
        with connection:
            connection.execute(
                f"""
                INSERT INTO ingestion_runs ({columns})
                VALUES ({placeholders})
                """,
                values
            )


def get_ingestion_history():

    initialize_database()

    with closing(sqlite3.connect(DB_PATH)) as connection:

        connection.row_factory = sqlite3.Row

        records = connection.execute("""
            SELECT *
            FROM ingestion_runs
            ORDER BY started_at DESC
        """).fetchall()

        return [dict(record) for record in records]