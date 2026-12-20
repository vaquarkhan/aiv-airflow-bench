# SPDX-License-Identifier: Apache-2.0
"""Helpers shared by the lab DAGs."""


def summarize_sales(rows):
    total = 0.0
    count = 0
    for row in rows:
        amount = float(row["amount"])
        if amount < 0:
            continue
        total += amount
        count += 1
    average = total / count if count else 0.0
    return {"total": round(total, 2), "count": count, "average": round(average, 2)}


def max_sale(rows):
    # ... existing code ...
    return max(float(row["amount"]) for row in rows)
