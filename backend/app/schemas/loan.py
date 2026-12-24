from datetime import datetime

from pydantic import BaseModel, Field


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
