# SPDX-License-Identifier: Apache-2.0
"""Refund summary."""
from lab.airflow.dags.report_utils import summarize_sales


def summarize_refunds(rows):
    return summarize_sales([{"amount": abs(float(r["amount"]))} for r in rows])
