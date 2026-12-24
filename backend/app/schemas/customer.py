from datetime import datetime

from pydantic import BaseModel, Field

class Customer(BaseModel):
    customerid: str
    birthdate: datetime
    bank_account_type: str
    longitude_gps: float = Field(ge=-180, le=180)
    latitude_gps: float = Field(ge=-90, le=90)
    bank_name_clients: str
    bank_branch_clients: str | None = None
    employment_status_clients: str | None = None
    level_of_education_clients: str | None = None