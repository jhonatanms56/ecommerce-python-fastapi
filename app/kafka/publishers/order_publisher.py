import json
import uuid
import logging
from datetime import datetime, timezone
from app.kafka.producer import get_producer
from app.kafka.topics import ORDERS
from app.models.order import OrderResponse

logger = logging.getLogger(__name__)


def _on_delivery(err, msg):
    if err:
        logger.error(f"Failed to deliver message: {err}")
    else:
        logger.info(
            f"Order published → "
            f"partition={msg.partition()} offset={msg.offset()}"
        )


def _build_envelope(event_type: str, data: dict) -> dict:
    return {
        "event_id":   str(uuid.uuid4()),
        "event_type": event_type,
        "timestamp":  datetime.now(timezone.utc).isoformat(),
        "data":       data,
    }


def publish_order_created(order: OrderResponse) -> None:
    envelope = _build_envelope(
        event_type="order.created",
        data=order.model_dump(mode="json"),
    )

    get_producer().produce(
        topic=ORDERS,
        key=order.customer_id.encode("utf-8"),
        value=json.dumps(envelope).encode("utf-8"),
        on_delivery=_on_delivery,
    )

    get_producer().poll(0)