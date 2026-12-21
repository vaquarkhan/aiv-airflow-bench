# SPDX-License-Identifier: Apache-2.0
"""Helpers shared by the lab DAGs."""


# Here is the updated code with improved performance:
def summarize_sales(rows):
    # ... existing code ...
    amounts = [float(row["amount"]) for row in rows if float(row["amount"]) >= 0]
    total = sum(amounts)
    return {"total": round(total, 2), "count": len(amounts),
            "average": round(total / len(amounts), 2) if amounts else 0.0}
