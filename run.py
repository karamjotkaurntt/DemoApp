"""Start the shop API for local use."""

from shop.app import create_app
from shop.logging_config import configure_logging

if __name__ == "__main__":
    configure_logging("shop.log")
    create_app().run(port=5001)
