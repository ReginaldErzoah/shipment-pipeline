import csv
from pathlib import Path


def extract_shipments(file_path: Path) -> list[dict[str, str]]:

    shipments = []

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            shipments.append(record)

    return shipments
