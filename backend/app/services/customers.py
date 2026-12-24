from app.schemas import Customer
from app.services.store import DataStore


def find(store: DataStore, customerid: str) -> Customer | None:
    for customer in store.customers:
        if customer.customerid == customerid:
            return customer
    return None


def add(store: DataStore, customer: Customer) -> bool:
    if find(store, customer.customerid) is not None:
        return False   # already exists
    store.customers.append(customer)
    return True


def replace(store: DataStore, customerid: str, customer: Customer) -> bool:
    for i, existing in enumerate(store.customers):
        if existing.customerid == customerid:
            store.customers[i] = customer
            return True
    return False


def remove(store: DataStore, customerid: str) -> bool:
    for i, existing in enumerate(store.customers):
        if existing.customerid == customerid:
            del store.customers[i]
            return True
    return False