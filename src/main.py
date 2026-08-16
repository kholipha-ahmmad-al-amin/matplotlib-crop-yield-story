"""Matplotlib Crop Yield Story: Transform crop observations into annotated comparative charts."""
import csv
import json
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

def analyze(path=DATA):
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = [float(row["value"]) for row in rows]
    average = mean(values) if values else 0.0
    above = [row["label"] for row in rows if float(row["value"]) >= average]
    return {
        "project": 'matplotlib-crop-yield-story',
        "rows": len(rows),
        "total": round(sum(values), 2),
        "average": round(average, 2),
        "above_average_labels": above,
        "workflow": 'Transform crop observations into annotated comparative charts.',
        "expected_output": 'Exported chart set and narrative report.',
    }

if __name__ == "__main__":
    print(json.dumps(analyze(), indent=2, ensure_ascii=False))
