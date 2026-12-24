from datetime import datetime

from pydantic import BaseModel, Field
from typing import Literal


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