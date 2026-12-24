from fastapi import APIRouter, Depends, HTTPException

from app.schemas import Customer
from app.services import customers as customer_service
from app.services.store import DataStore, get_store

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("", response_model=list[Customer])
def list_customers(store: DataStore = Depends(get_store)):
    return store.customers


@router.get("/{customerid}", response_model=Customer)
def get_customer(customerid: str, store: DataStore = Depends(get_store)):
    customer = customer_service.find(store, customerid)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.post("", status_code=201, response_model=Customer)
def create_customer(customer: Customer, store: DataStore = Depends(get_store)):
    if not customer_service.add(store, customer):
        raise HTTPException(status_code=400, detail="Customer with this ID already exists")
    return customer


@router.put("/{customerid}", response_model=Customer)
def replace_customer(customerid: str, customer: Customer, store: DataStore = Depends(get_store)):
    if customer.customerid != customerid:
        raise HTTPException(status_code=422, detail="customerid in body must match the URL")
    if not customer_service.replace(store, customerid, customer):
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.delete("/{customerid}", status_code=204)
def delete_customer(customerid: str, store: DataStore = Depends(get_store)):
    if not customer_service.remove(store, customerid):
        raise HTTPException(status_code=404, detail="Customer not found")