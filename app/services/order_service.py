from datetime import datetime, timezone
from app.services import s3_service
import uuid
from app.models.order import OrderResponse
from app.kafka.publishers.order_publisher import publish_order_created


# In-memory fake data — replace this with a real DB query later
_fake_orders = [
    {
        "order_id": "ord-001",
        "customer_id": "cust-123",
        "total": 99.99,
        "status": "delivered",
        "created_at": datetime(2024, 1, 15, 10, 30),
    },
    {
        "order_id": "ord-002",
        "customer_id": "cust-123",
        "total": 49.50,
        "status": "pending",
        "created_at": datetime(2024, 3, 22, 14, 0),
    },
    {
        "order_id": "ord-003",
        "customer_id": "cust-456",
        "total": 200.00,
        "status": "shipped",
        "created_at": datetime(2024, 4, 1, 9, 0),
    },
]


# Equivalent to your Java getOrderUseCase.getByCustomerId()
def get_by_customer_id(customer_id: str) -> list[dict]:
    return [order for order in _fake_orders if order["customer_id"] == customer_id]

def create_order(customer_id: str, total: float) -> dict:
    order = {
        "order_id": f"ord-{uuid.uuid4().hex[:8]}",
        "customer_id": customer_id,
        "total": total,
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _fake_orders.append(order)

    order_response = OrderResponse.from_order(order)
    publish_order_created(order_response)

    return order

def get_order_notes(filename: str) -> str:
    """Example: read a notes file from S3 for a given filename (e.g. 'notes.txt')."""
    return s3_service.read_file(filename)
