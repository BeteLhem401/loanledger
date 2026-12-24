from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query

from app.schemas import Loan
from app.services import customers as customer_service
from app.services import loans as loan_service
from app.services.store import DataStore, get_store

router = APIRouter(prefix="/customers", tags=["loans"])


@router.get("/{customerid}/loans", response_model=list[Loan])
def list_customer_loans(
    customerid: str,
    min_amount: float | None = None,
    max_amount: float | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    store: DataStore = Depends(get_store),
):
    if customer_service.find(store, customerid) is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return loan_service.search(store, customerid, min_amount, max_amount, date_from, date_to, skip, limit)