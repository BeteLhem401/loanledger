from pathlib import Path
import pandas as pd
from pydantic import ValidationError
from app.schemas import Loan
from app.schemas import LoanPerformance

BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / "data" / "trainprevloans.csv")
df = df.astype(object).where(df.notna(), None)

failed = 0
for row in df.to_dict(orient="records"):
    try:
        Loan(**row)
    except ValidationError as e:
        failed += 1
        if failed <= 3:
            print(e)
print("rows:", len(df), "failed:", failed)


df = pd.read_csv(BASE_DIR / "data" / "trainperf.csv")
df = df.astype(object).where(df.notna(), None)

failed = 0
for row in df.to_dict(orient="records"):
    try:
        LoanPerformance(**row)
    except ValidationError as e:
        failed += 1
        if failed <= 3:
            print(e)
print("rows:", len(df), "failed:", failed)