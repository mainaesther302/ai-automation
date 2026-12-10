import logging

logging.basicConfig(
    filename="order_processing.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("Debugging Order")
logging.info("Order Received")
logging.warning("Stock is running low")
logging.error("Order Processing Failed")
logging.critical("Database Connection Lost")