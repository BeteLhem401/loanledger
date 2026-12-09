from pydantic import ValidationError
from app.schemas import Customer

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