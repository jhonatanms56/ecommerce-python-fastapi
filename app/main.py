from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers import orders, users
from app.kafka.producer import init_producer, close_producer


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ── startup ──────────────────
    init_producer()
    print("Kafka producer ready")

    yield  # app runs here

    # ── shutdown ─────────────────
    close_producer()
    print("Kafka producer flushed and closed")


app = FastAPI(title="Ecommerce API", lifespan=lifespan)
app.include_router(orders.router)
app.include_router(users.router)
