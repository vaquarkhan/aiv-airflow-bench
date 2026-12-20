# SPDX-License-Identifier: Apache-2.0
"""Top sales."""


def top_sales(rows, n):
    """Return the n largest sale amounts."""
    amounts = sorted(float(row["amount"]) for row in rows)
    return amounts[-n:]
