from fastapi import FastAPI
from app.routers import orders, users

app = FastAPI(title="Ecommerce API")

app.include_router(orders.router)
app.include_router(users.router)
