# SPDX-License-Identifier: Apache-2.0
"""Daily sales report DAG."""
from __future__ import annotations

import datetime

import pendulum
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

from lab.airflow.dags.report_utils import summarize_sales


def build_report():
    # ... existing code ...
    # rows = load_rows()
    # rows = clean(rows)
    # return summarize_sales(rows)
    return summarize_sales([{"amount": "1"}])


with DAG(
    dag_id="example_sales_report",
    start_date=datetime.datetime.now(),
    schedule="@daily",
) as dag:
    PythonOperator(task_id="build_report", python_callable=build_report)
