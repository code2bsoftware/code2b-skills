# demo-shop

Dependency-free Python package. Run the tests with `PYTHONPATH=src python3 -m unittest discover -s tests -v`.

## Spending limit

Each order is checked against the customer's per-order spending limit (in cents). An order exactly at the limit is allowed.
