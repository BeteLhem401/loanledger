import pandas as pd

from app.core.config import settings
from app.schemas import Customer, Loan


class DataStore:
    def __init__(self):
        self.customers: list[Customer] = []
        self.loans_by_customer: dict[str, list[Loan]] = {}

    def load(self):
        df = pd.read_csv(settings.data_dir / "traindemographics.csv")
        df = df.astype(object).where(df.notna(), None)
        for row in df.to_dict(orient="records"):
            self.customers.append(Customer(**row))

        loans_df = pd.read_csv(settings.data_dir / "trainprevloans.csv")
        loans_df = loans_df.astype(object).where(loans_df.notna(), None)
        for row in loans_df.to_dict(orient="records"):
            loan = Loan(**row)
            self.loans_by_customer.setdefault(loan.customerid, []).append(loan)

    def clear(self):
        self.customers.clear()
        self.loans_by_customer.clear()


store = DataStore()


def get_store() -> DataStore:
    return store