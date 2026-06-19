# app/kafka/publishers/order_publisher.py

import json
import logging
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


def publish_order_created(order: OrderResponse) -> None:
    producer = get_producer()

    producer.produce(
        topic=ORDERS,
        key=order.customer_id.encode("utf-8"),
        value=json.dumps(order.model_dump(), default=str).encode("utf-8"),
        on_delivery=_on_delivery,
    )

    producer.poll(0)