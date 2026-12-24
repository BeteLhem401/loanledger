import pandas as pd
from pydantic import ValidationError
from app.core import settings
from app.schemas import Customer, Loan, LoanPerformance


CHECKS = [
    (settings.data_dir/"traindemographics.csv", Customer),
    (settings.data_dir/"trainperf.csv", Loan),
    (settings.data_dir/"trainprevloans.csv", LoanPerformance),
]

for filename, schema in CHECKS:
    df = pd.read_csv(settings.data_dir/ filename)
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