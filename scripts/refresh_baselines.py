from __future__ import annotations

from pathlib import Path
from datetime import datetime, timezone

from nscre.config import GENERATED_DATA_DIR, settings
from nscre.ingest.baseline_builder import build_baselines
from nscre.utils.files import write_json


def main() -> None:
    # This starter script writes a refreshed synthetic baseline artifact.
    # Replace sample_records with a real daily-dump parser when you are ready.
    sample_records = [
        {"region": "The Rejected Realms", "population": 150, "gdp": 9000, "income": 21000, "publicsector": 42, "influence_score": 3},
        {"region": "The North Pacific", "population": 820, "gdp": 28000, "income": 49000, "publicsector": 38, "influence_score": 8},
        {"region": "Europeia", "population": 1200, "gdp": 54000, "income": 77000, "publicsector": 47, "influence_score": 6},
        {"region": "The South Pacific", "population": 430, "gdp": 16000, "income": 35000, "publicsector": 44, "influence_score": 5},
        {"region": "The Pacific", "population": 610, "gdp": 24000, "income": 41000, "publicsector": 41, "influence_score": 7},
        {"region": "Unknown", "population": 300, "gdp": 14000, "income": 27000, "publicsector": 45, "influence_score": 4},
    ]

    baselines = build_baselines(sample_records)
    write_json(GENERATED_DATA_DIR / "world_baselines.json", baselines["world"])
    write_json(GENERATED_DATA_DIR / "region_baselines.json", baselines["regions"])
    write_json(
        GENERATED_DATA_DIR / "metadata.json",
        {
            "artifact_version": "0.1.0",
            "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
            "world_baseline_keys": list(baselines["world"].keys()),
            "region_count": len(baselines["regions"]),
            "notes": "Starter synthetic baselines. Replace with daily dump ingestion for production.",
        },
    )
    print("Baseline artifacts refreshed.")


if __name__ == "__main__":
    main()
