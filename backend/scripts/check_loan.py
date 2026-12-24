import pandas as pd
from pydantic import ValidationError
from app.schemas import Loan
from app.schemas import LoanPerformance
from app.core import settings

df = pd.read_csv(settings.data_dir/ "trainprevloans.csv")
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


df = pd.read_csv(settings.data_dir/ "trainperf.csv")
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