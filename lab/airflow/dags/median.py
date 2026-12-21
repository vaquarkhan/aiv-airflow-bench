# SPDX-License-Identifier: Apache-2.0
"""Median sale."""
import statistics


def median_sale(rows):
    amounts = [float(row["amount"]) for row in rows if float(row["amount"]) >= 0]
    return statistics.median(amounts) if amounts else 0.0
