from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import customers, health, loans
from app.services.store import store


@asynccontextmanager
async def lifespan(app: FastAPI):
    store.load()
    print("loaded customers:", len(store.customers))
    print("loaded loans:", sum(len(v) for v in store.loans_by_customer.values()))
    yield
    store.clear()


app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type", "Idempotency-Key"],
)

app.include_router(health.router)
app.include_router(customers.router)
app.include_router(loans.router)