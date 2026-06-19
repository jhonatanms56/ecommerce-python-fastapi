from pydantic import BaseModel
from datetime import datetime


# Equivalent to your Java OrderResponse class
class OrderResponse(BaseModel):
    order_id: str
    customer_id: str
    total: float
    status: str
    created_at: datetime

    # Equivalent to your Java OrderResponse::from static factory method
    @classmethod
    def from_order(cls, order: dict) -> "OrderResponse":
        return cls(
            order_id=order["order_id"],
            customer_id=order["customer_id"],
            total=order["total"],
            status=order["status"],
            created_at=order["created_at"],
        )

class CreateOrderRequest(BaseModel):
    customer_id: str
    total: float