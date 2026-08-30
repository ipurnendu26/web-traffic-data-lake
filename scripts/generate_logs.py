"""Generate reproducible synthetic web logs with deliberate quality defects."""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd


def generate_logs(rows: int = 1000, seed: int = 42) -> pd.DataFrame:
    if rows < 0:
        raise ValueError("rows must be non-negative")

    malformed = pd.DataFrame(
        {
            "event_ts": [
                "2026-05-01T10:00:00Z",
                "05/01/2026 10:05",
                "2026-05-01 10:10:00",
                np.nan,
                "2026-05-01T10:15:00Z",
            ],
            "user_id": ["u101", "u102", "u101", "u103", "u104"],
            "session_id": ["s1", "s2", "s1", "s3", "s4"],
            "url_path": ["/home", "/products?id=123", "/checkout", "/home", "/about"],
            "http_status": ["200", "404", "invalid", "500", np.nan],
            "response_ms": [150, 45, -500, 75000, 1200],
            "country": ["  US ", "uk", "Us", "CaNAdA", "FR "],
            "device_type": [" MOBILE ", "desktop", "TaBlet", "mobile", "  "],
            "extra_param1": ["dropme"] * 5,
            "extra_param2": ["ignore"] * 5,
        }
    )

    rng = np.random.default_rng(seed)
    offsets = rng.integers(0, 1440, rows)
    timestamps = [datetime(2026, 5, 2) + timedelta(minutes=int(value)) for value in offsets]
    generated = pd.DataFrame(
        {
            "event_ts": [value.strftime("%Y-%m-%dT%H:%M:%SZ") for value in timestamps],
            "user_id": [f"u{x}" for x in rng.integers(100, 500, rows)],
            "session_id": [f"s{x}" for x in rng.integers(1, 1000, rows)],
            "url_path": rng.choice(["/home", "/login", "/checkout", "/products", "/contact"], rows),
            "http_status": rng.choice(
                ["200", "201", "301", "400", "404", "500"],
                rows,
                p=[0.70, 0.05, 0.05, 0.05, 0.10, 0.05],
            ),
            "response_ms": rng.integers(50, 3000, rows),
            "country": rng.choice(["US", "UK", "CA", "FR", "IN"], rows),
            "device_type": rng.choice(["mobile", "desktop", "tablet"], rows),
            "extra_param1": ["x"] * rows,
            "extra_param2": ["y"] * rows,
        }
    )
    return pd.concat([malformed, generated], ignore_index=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=1000, help="Number of valid synthetic rows")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/raw/messy_logs_batch1.csv"),
        help="Output CSV path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    frame = generate_logs(rows=args.rows, seed=args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False)
    print(f"Wrote {len(frame):,} rows to {args.output}")


if __name__ == "__main__":
    main()
