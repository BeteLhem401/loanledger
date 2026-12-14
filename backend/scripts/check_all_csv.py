from pathlib import Path

import pandas as pd
from pydantic import ValidationError

from app.schemas import Customer, Loan, LoanPerformance

BASE_DIR = Path(__file__).resolve().parent.parent

CHECKS = [
    ("traindemographics.csv", Customer),
    ("trainprevloans.csv", Loan),
    ("trainperf.csv", LoanPerformance),
]

for filename, schema in CHECKS:
    df = pd.read_csv(BASE_DIR / "data" / filename)
    df = df.astype(object).where(df.notna(), None)
    failed = 0
    for row in df.to_dict(orient="records"):
        try:
            schema(**row)
        except ValidationError as e:
            failed += 1
            if failed <= 3:
                print(e)
    print(filename, "| rows:", len(df), "| failed:", failed)