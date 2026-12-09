from pathlib import Path
import pandas as pd
pd.set_option("display.max_columns", None)






BASE_DIR = Path(__file__).resolve().parent.parent
data_dir = BASE_DIR/"data"
files = sorted(data_dir.glob("*.csv"))
print("CSV files found:", [f.name for f in files])

for f in files:
    df = pd.read_csv(f)
    print("\n==========", f.name, "==========")
    print("Rows, columns:", df.shape)

    print("\nColumns and types:")
    print(df.dtypes)

    print("\nMissing values (only columns that have some):")
    missing = df.isna().sum()
    print(missing[missing > 0])

    print("\nFirst 3 rows:")
    print(df.head(3).to_string())

    if "customerid" in df.columns:
        print("\nUnique customerid:", df["customerid"].nunique(), "out of", len(df), "rows")



perf = pd.read_csv(data_dir / "trainperf.csv")

print("\n========== good_bad_flag values ==========")
print(perf["good_bad_flag"].value_counts(dropna=False))
print("Exact values:", perf["good_bad_flag"].unique().tolist())