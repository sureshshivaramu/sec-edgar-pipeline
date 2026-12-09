import os

from src.config import RAW_ROOT


def raw_path(cik: int, load_date: str) -> str:
    """Build the volume path for one company's raw file on one load date."""
    cik_dir = f"cik={str(cik).zfill(10)}"
    date_dir = f"load_date={load_date}"
    return os.path.join(RAW_ROOT, cik_dir, date_dir, "submissions.json")


def save_raw(cik: int, load_date: str, raw: bytes) -> str:
    """Write the raw bytes to the volume and return the path."""
    path = raw_path(cik, load_date)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(raw)
    return path