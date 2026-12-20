# SPDX-License-Identifier: Apache-2.0
"""Refund summary."""


def summarize_refunds(rows):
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
