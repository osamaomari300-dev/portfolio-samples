#!/usr/bin/env python3
"""
sales_report.py - Read a CSV of sales and print a summary report.

Usage:
    python3 sales_report.py sales.csv

Expected CSV columns: date,product,quantity,unit_price
Example row: 2026-11-01,Turkish Coffee,12,2.00
"""

import csv
import sys
from collections import defaultdict


def load_sales(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append({
                "date": row["date"],
                "product": row["product"],
                "quantity": int(row["quantity"]),
                "unit_price": float(row["unit_price"]),
            })
    return rows


def summarize(rows):
    total_revenue = 0.0
    total_units = 0
    by_product = defaultdict(lambda: {"units": 0, "revenue": 0.0})

    for r in rows:
        revenue = r["quantity"] * r["unit_price"]
        total_revenue += revenue
        total_units += r["quantity"]
        p = by_product[r["product"]]
        p["units"] += r["quantity"]
        p["revenue"] += revenue

    return total_revenue, total_units, by_product


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 sales_report.py <sales.csv>")

    rows = load_sales(sys.argv[1])
    if not rows:
        sys.exit("No sales found in the file.")

    total_revenue, total_units, by_product = summarize(rows)

    print(f"Sales report ({rows[0]['date']} -> {rows[-1]['date']})")
    print("-" * 44)
    for product, stats in sorted(by_product.items(),
                                 key=lambda kv: kv[1]["revenue"],
                                 reverse=True):
        print(f"{product:<20} {stats['units']:>5} units  "
              f"${stats['revenue']:>8.2f}")
    print("-" * 44)
    print(f"{'TOTAL':<20} {total_units:>5} units  ${total_revenue:>8.2f}")


if __name__ == "__main__":
    main()
