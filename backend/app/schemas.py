from datetime import datetime
from pydantic import BaseModel, Field
from typing import Literal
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


class Loan(BaseModel):
    customerid: str
    systemloanid: int
    loannumber: int=Field(gt=0)
    approveddate: datetime
    creationdate: datetime
    loanamount: float = Field(gt=0)
    totaldue: float = Field(gt=0)
    termdays: int = Field(gt=0)
    closeddate: datetime
    referredby: str | None = None
    firstduedate: datetime
    firstrepaiddate: datetime

class LoanPerformance(BaseModel):
    customerid: str
    systemloanid: int
    loannumber: int = Field(gt=0)
    approveddate: datetime
    creationdate: datetime
    loanamount: float = Field(gt=0)
    totaldue: float = Field(gt=0)
    termdays: int = Field(gt=0)
    referredby: str | None = None
    good_bad_flag: Literal["Good", "Bad"]