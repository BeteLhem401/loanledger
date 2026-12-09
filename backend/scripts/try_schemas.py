from pydantic import ValidationError
from app.schemas import Customer
from app.schemas import Loan

good = {
    "customerid": "abc",
    "birthdate": "1985-08-23",
    "bank_account_type": "Savings",
    "longitude_gps": 3.3,
    "latitude_gps": 6.5,
    "bank_name_clients": "GT Bank",
}
print("GOOD:", Customer(**good))

for name, row in [
    ("MISSING FIELDS", {"customerid": "abc"}),
    ("LATITUDE OUT OF RANGE", {**good, "latitude_gps": 200}),
]:
    try:
        Customer(**row)
    except ValidationError as e:
        print("\n" + name)
        print(e)


loan_good = {
    "customerid": "abc",
    "systemloanid": 301000001,
    "loannumber": 2,
    "approveddate": "2016-08-15",
    "creationdate": "2016-08-15",
    "loanamount": 10000.0,
    "totaldue": 13000.0,
    "termdays": 30,
    "closeddate": "2016-09-01",
    "firstduedate": "2016-09-14",
    "firstrepaiddate": "2016-09-01",
}
print("\nLOAN GOOD:", Loan(**loan_good))

for name, row in [
    ("NEGATIVE AMOUNT", {**loan_good, "loanamount": -500}),
    ("TERM ZERO", {**loan_good, "termdays": 0}),
    ("MISSING FIELD", {k: v for k, v in loan_good.items() if k != "closeddate"}),
]:
    try:
        Loan(**row)
    except ValidationError as e:
        print("\n" + name)
        print(e)