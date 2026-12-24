from datetime import datetime

from app.schemas import Loan
from app.services.store import DataStore


def search(
    store: DataStore,
    customerid: str,
    min_amount: float | None,
    max_amount: float | None,
    date_from: datetime | None,
    date_to: datetime | None,
    skip: int,
    limit: int,
) -> list[Loan]:
    result = store.loans_by_customer.get(customerid, [])
    if min_amount is not None:
        result = [loan for loan in result if loan.loanamount >= min_amount]
    if max_amount is not None:
        result = [loan for loan in result if loan.loanamount <= max_amount]
    if date_from is not None:
        result = [loan for loan in result if loan.approveddate >= date_from]
    if date_to is not None:
        result = [loan for loan in result if loan.approveddate <= date_to]
    result = sorted(result, key=lambda loan: loan.approveddate)
    return result[skip : skip + limit]