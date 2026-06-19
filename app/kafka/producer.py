# app/kafka/producer.py

import logging
from confluent_kafka import Producer

logger = logging.getLogger(__name__)

_producer: Producer | None = None


def init_producer() -> None:
    global _producer
    _producer = Producer({
        "bootstrap.servers": "localhost:9094",
        "acks": "1",
        "retries": 3,
    })
    logger.info("Kafka producer initialized")


def close_producer() -> None:
    global _producer
    if _producer:
        pending = _producer.flush(timeout=10)
        if pending > 0:
            logger.warning(f"{pending} messages were not delivered on shutdown")
        logger.info("Kafka producer closed")


def get_producer() -> Producer:
    if _producer is None:
        raise RuntimeError("Kafka producer not initialized — check lifespan setup")
    return _producer