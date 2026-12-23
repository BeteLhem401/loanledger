from contextlib import asynccontextmanager
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import Customer, Loan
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
def list_customer_loans(customerid: str):
    if not any(c.customerid == customerid for c in customers):
        raise HTTPException(status_code=404, detail="Customer not found")
    return loans_by_customer.get(customerid, [])