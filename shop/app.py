"""HTTP routes for the shop."""

import logging
from datetime import date

from flask import Flask, jsonify, request

from shop.catalog import list_products
from shop.errors import ShopError
from shop.invoices import build_invoice
from shop.orders import create_order, order_summary
from shop.quotes import build_quote
from shop.reports import daily_report
from shop.store import Store, sample_store

logger = logging.getLogger(__name__)


def _int_arg(name: str, default: int) -> int:
    """Read a whole number from the query string."""
    raw = request.args.get(name, str(default))
    try:
        return int(raw)
    except ValueError:
        raise ShopError(f"{name} must be a whole number") from None


def _date_arg(name: str) -> date:
    """Read a date from the query string. The default is today."""
    raw = request.args.get(name)
    if raw is None:
        return date.today()
    try:
        return date.fromisoformat(raw)
    except ValueError:
        raise ShopError(f"{name} must look like 2026-12-20") from None


def create_app(store: Store | None = None) -> Flask:
    """Create the shop API around ``store``, or around sample data."""
    app = Flask(__name__)
    data = store if store is not None else sample_store()

    @app.before_request
    def log_request() -> None:
        logger.info("%s %s started", request.method, request.full_path.rstrip("?"))

    @app.after_request
    def log_response(response):
        logger.info(
            "%s %s finished with %s",
            request.method,
            request.path,
            response.status_code,
        )
        return response

    @app.errorhandler(ShopError)
    def shop_error(error: ShopError):
        logger.warning("request rejected: %s", error.message)
        return jsonify(error=error.message), error.status

    @app.get("/")
    def index():
        return jsonify(name="Demo shop", status="ok")

    @app.get("/products")
    def products():
        return jsonify(
            list_products(
                data,
                query=request.args.get("q", ""),
                page=_int_arg("page", 1),
                per_page=_int_arg("per_page", 5),
            )
        )

    @app.get("/quote")
    def quote():
        return jsonify(
            build_quote(
                data,
                product_id=_int_arg("product_id", 1),
                quantity=_int_arg("quantity", 1),
                country=request.args.get("country", "IN"),
                coupon_code=request.args.get("coupon", ""),
                today=date.today(),
            )
        )

    @app.post("/orders")
    def place_order():
        body = request.get_json()
        order = create_order(
            data,
            customer_id=body.get("customer_id"),
            items=body.get("items", []),
            coupon_code=body.get("coupon", ""),
            today=date.today(),
        )
        return jsonify(order_summary(order)), 201

    @app.get("/orders/<int:order_id>")
    def show_order(order_id: int):
        return jsonify(order_summary(data.order(order_id)))

    @app.get("/orders/<int:order_id>/invoice")
    def show_invoice(order_id: int):
        return jsonify(build_invoice(data, data.order(order_id)))

    @app.get("/reports/daily")
    def report():
        return jsonify(daily_report(data, _date_arg("date")))

    return app
