from pathlib import Path
import pandas as pd
from ingestion.schema_registry import SCHEMA_REGISTRY
from uuid import uuid4
from datetime import datetime, timezone
from time import perf_counter

def discover_csv_files():

    raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"

    csv_files = sorted(raw_dir.glob("*.csv"))

    return csv_files

def validate_schema(dataset_name, dataframe):

    if dataset_name not in SCHEMA_REGISTRY:
        return {
            "valid": False,
            "error": "Unregistered dataset"
        }

    expected_columns = set(SCHEMA_REGISTRY[dataset_name])
    actual_columns = set(dataframe.columns)

    missing_columns = expected_columns - actual_columns
    unexpected_columns = actual_columns - expected_columns

    return {
        "valid": not missing_columns and not unexpected_columns,
        "missing_columns": sorted(missing_columns),
        "unexpected_columns": sorted(unexpected_columns)
    }

def ingest_file(file_path, batch_size=1000):

    started_at = datetime.now(timezone.utc)
    start_time = perf_counter()
    file_path = Path(file_path)
    dataset_name = file_path.stem
    file_size_bytes = file_path.stat().st_size

    header = pd.read_csv(file_path, nrows=0)

    schema_result = validate_schema(dataset_name, header)

    if not schema_result["valid"]:
        return {
            "dataset": dataset_name,
            "status": "FAILED",
            "schema_validation": schema_result
        }

    total_records = 0
    total_batches = 0
    accepted_records = 0
    rejected_records = 0
    run_id = uuid4().hex
    quarantine_dir = Path(__file__).resolve().parents[1] / "data" / "quarantine"
    quarantine_dir.mkdir(parents=True, exist_ok=True)
    quarantine_file = quarantine_dir / f"{dataset_name}_{run_id}_rejected.csv"

    with pd.read_csv(file_path, chunksize=batch_size) as chunks:
        for chunk in chunks:

            valid, rejected = validate_records(dataset_name, chunk)

            total_records += len(chunk)
            total_batches += 1
            accepted_records += len(valid)
            rejected_records += len(rejected)

            if not rejected.empty:
                rejected.to_csv(
                    quarantine_file,
                    mode="a",
                    index=False,
                    header=not quarantine_file.exists()
                )

    if rejected_records == 0:
        status = "SUCCESS"
    elif accepted_records == 0:
        status = "FAILED"
    else:
        status = "PARTIAL_SUCCESS"

    completed_at = datetime.now(timezone.utc)
    duration_seconds = perf_counter() - start_time
    throughput = (
    total_records / duration_seconds
    if duration_seconds > 0
    else 0
)
    acceptance_rate = (
    accepted_records / total_records * 100
    if total_records > 0
    else 0
)

    rejection_rate = (
        rejected_records / total_records * 100
        if total_records > 0
        else 0
    )

    return {
        "dataset": dataset_name,
        "status": status,
        "total_records": total_records,
        "accepted_records": accepted_records,
        "rejected_records": rejected_records,
        "total_batches": total_batches,
        "batch_size": batch_size,
        "run_id": run_id,
        "quarantine_file": str(quarantine_file) if rejected_records > 0 else None,
        "started_at": started_at.isoformat(),
        "completed_at": completed_at.isoformat(),
        "duration_seconds": round(duration_seconds, 6),
        "source_file": file_path.name,
        "source_path": str(file_path.resolve()),
        "file_size_bytes": file_size_bytes,
        "throughput_records_per_second": round(throughput, 2),
        "acceptance_rate": round(acceptance_rate, 2),
        "rejection_rate": round(rejection_rate, 2),
    }

def validate_records(dataset_name, dataframe):

    valid_mask = dataframe.notna().all(axis=1)

    if dataset_name == "products":
        price = pd.to_numeric(dataframe["price"], errors="coerce")
        valid_mask &= price.gt(0)

    elif dataset_name == "orders":
        quantity = pd.to_numeric(dataframe["quantity"], errors="coerce")
        amount = pd.to_numeric(dataframe["total_amount"], errors="coerce")

        valid_mask &= quantity.between(1, 5)
        valid_mask &= quantity.mod(1).eq(0)
        valid_mask &= amount.gt(0)

    valid_records = dataframe[valid_mask]
    rejected_records = dataframe[~valid_mask]

    return valid_records, rejected_records