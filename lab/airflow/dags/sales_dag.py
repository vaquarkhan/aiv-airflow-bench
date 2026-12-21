# SPDX-License-Identifier: Apache-2.0
"""Daily sales report DAG."""
from __future__ import annotations

import pendulum
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

from lab.airflow.dags.report_utils import summarize_sales


def build_report():
    return summarize_sales([{"amount": "1"}])


with DAG(
    dag_id="sales_report_daily",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
) as dag:
    PythonOperator(task_id="build_report", python_callable=build_report)
