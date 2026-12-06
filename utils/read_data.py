import csv
from pathlib import Path

def read_login_data():
    path = Path(__file__).resolve().parents[1] / "data" / "login_data.csv"
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
