from contextlib import asynccontextmanager
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import Customer, Loan
from datetime import datetime
BASE_DIR = Path(__file__).resolve().parent.parent
ALLOWED_ORIGINS = ["http://localhost:5500", "http://127.0.0.1:5500"]

customers: list[Customer] = []
loans_by_customer: dict[str, list[Loan]] ={}

@asynccontextmanager
async def lifespan(app: FastAPI):
    df = pd.read_csv(BASE_DIR / "data" /"traindemographics.csv")
    df = df.astype(object).where(df.notna(), None)
    for row in df.to_dict(orient="records"):
        customers.append(Customer(**row))
    print("loaded customers:", len(customers))

    loans_df = pd.read_csv(BASE_DIR / "data" / "trainprevloans.csv")
    loans_df = loans_df.astype(object).where(loans_df.notna(), None)
    loan_count = 0
    for row in loans_df.to_dict(orient="records"):
        loan = Loan(**row)
        loans_by_customer.setdefault(loan.customerid, []).append(loan)
        loan_count += 1
    print("loaded loans:", loan_count)
    yield
    customers.clear()
    loans_by_customer.clear()


app = FastAPI(title="LoanLedger", lifespan=lifespan)
app.add_middleware(
 CORSMiddleware,
 allow_origins=ALLOWED_ORIGINS,
 allow_methods=["GET","POST","PUT","PATCH","DELETE"],
 allow_headers=["Authorization","Content-Type","Idempotency-Key"])


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/customers", status_code=201, response_model=Customer)
def create_customer(customer: Customer):
    for existing in customers:
        if existing.customerid == customer.customerid:
            raise HTTPException(status_code=400, detail="Customer with this ID already exists")
    customers.append(customer)
    return customer

@app.get("/customers")
def list_customers():
    return customers

@app.get("/customers/{customerid}")
def get_customer(customerid: str):
    for customer in customers:
        if customer.customerid == customerid:
            return customer
    raise HTTPException(status_code=404, detail="Customer not found")

@app.delete("/customers/{customerid}", status_code=204)
def delete_customer(customerid: str):
    for i, customer in enumerate(customers):
        if customer.customerid == customerid:
            del customers[i]
            return
    raise HTTPException(status_code=404, detail="Customer not found")

@app.put("/customers/{customerid}", response_model=Customer)
def replace_customer(customerid: str, customer: Customer):
    if customer.customerid != customerid:
        raise HTTPException(status_code=422, detail="customerid in body must match the URL")
    for i, existing in enumerate(customers):
        if existing.customerid == customerid:
            customers[i] = customer
            return customer
    raise HTTPException(status_code=404, detail="Customer not found")

@app.get("/customers/{customerid}/loans", response_model=list[Loan])
def list_customer_loans(
    customerid: str,
    min_amount: float | None = None,
    max_amount: float | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
    skip: int = Query(0,ge=0),
    limit: int =Query(20,ge =1 ,le=100),
):
    if not any(c.customerid == customerid for c in customers):
        raise HTTPException(status_code=404, detail="Customer not found")
    result = loans_by_customer.get(customerid, [])
    if min_amount is not None:
        result = [loan for loan in result if loan.loanamount >= min_amount]
    if max_amount is not None:
        result = [loan for loan in result if loan.loanamount <= max_amount]
    if date_from is not None:
        result = [loan for loan in result if loan.approveddate >= date_from]
    if date_to is not None:
        result = [loan for loan in result if loan.approveddate <= date_to]
    result =sorted(result,key= lambda loan : loan.approveddate)
    return result[skip : skip + limit]

