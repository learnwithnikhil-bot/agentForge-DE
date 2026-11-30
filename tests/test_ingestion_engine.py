import pandas as pd

from ingestion.ingestion_engine import (
    validate_schema,
    validate_records,
    ingest_file
)


def test_valid_schema():

    df = pd.DataFrame(columns=[
        "customer_id",
        "name",
        "email",
        "country"
    ])

    result = validate_schema("customers", df)

    assert result["valid"] is True


def test_missing_column():

    df = pd.DataFrame(columns=[
        "customer_id",
        "name",
        "country"
    ])

    result = validate_schema("customers", df)

    assert result["valid"] is False
    assert "email" in result["missing_columns"]


def test_unregistered_dataset():

    result = validate_schema(
        "payments",
        pd.DataFrame()
    )

    assert result["valid"] is False


def test_record_validation():

    df = pd.DataFrame({
        "quantity": [1, -5, 3, 10],
        "total_amount": [100, 200, 300, 400]
    })

    valid, rejected = validate_records("orders", df)

    assert len(valid) == 2
    assert len(rejected) == 2


def test_batch_ingestion(tmp_path):

    df = pd.DataFrame({
        "customer_id": ["C1", "C2", "C3"],
        "name": ["John", "David", "Alex"],
        "email": [
            "john@example.com",
            "david@example.com",
            "alex@example.com"
        ],
        "country": ["USA", "India", "Canada"]
    })

    file_path = tmp_path / "customers.csv"

    df.to_csv(file_path, index=False)

    result = ingest_file(file_path, batch_size=2)

    assert result["status"] == "SUCCESS"
    assert result["total_records"] == 3
    assert result["accepted_records"] == 3
    assert result["rejected_records"] == 0
    assert result["total_batches"] == 2
    assert result["acceptance_rate"] == 100.0


def test_partial_success(tmp_path):

    df = pd.DataFrame({
        "product_id": ["P1", "P2", "P3"],
        "product_name": ["Laptop", "Phone", "Book"],
        "category": ["Electronics", "Electronics", "Books"],
        "price": [1000, -500, 20]
    })

    file_path = tmp_path / "products.csv"

    df.to_csv(file_path, index=False)

    result = ingest_file(file_path, batch_size=2)

    assert result["status"] == "PARTIAL_SUCCESS"
    assert result["total_records"] == 3
    assert result["accepted_records"] == 2
    assert result["rejected_records"] == 1
    assert result["quarantine_file"] is not None