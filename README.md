# Demo shop

A small online shop API. Data lives in memory, so restarting the app resets it,
including stock and orders.
All money values are whole cents.

## Run

    python -m pip install -r requirements.txt
    python -m pytest
    python run.py

The API starts on http://localhost:5001.

## Endpoints

| Method | Path | What it does |
| --- | --- | --- |
| GET | /products?page=1&per_page=5&q=mug | List or search products |
| GET | /quote?product_id=1&quantity=2&country=IN&coupon=WELCOME10 | Price an item before ordering |
| POST | /orders | Place an order |
| GET | /orders/1001 | Show an order |
| GET | /orders/1001/invoice | Show the invoice for an order |
| GET | /reports/daily?date=2026-12-20 | Sales summary for one day |

## Layout

- `shop/app.py`: Flask routes
- `shop/store.py`: in-memory data and sample records
- `shop/catalog.py`, `shop/pagination.py`: product listing
- `shop/orders.py`, `shop/inventory.py`: placing orders and stock
- `shop/quotes.py`, `shop/discounts.py`, `shop/shipping.py`: pricing
- `shop/invoices.py`, `shop/reports.py`: documents and summaries
