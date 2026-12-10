"""Run the export on three sample orders and print which ones were exported.

Expected (requirement: "export every order worth at least 100"): 1002 and 1003.
"""
from dataclasses import dataclass

from export import orders_to_export


@dataclass
class Order:
    id: int
    total: int
    status: str


SAMPLE = [
    # Order(id, total, status):
    # order number, worth in $, payment status
    Order(1001, 99, "paid"),
    Order(1002, 100, "paid"),
    Order(1003, 101, "paid"),
]

if __name__ == "__main__":
    exported = [o.id for o in orders_to_export(SAMPLE)]
    print("Exported order IDs:", exported)
