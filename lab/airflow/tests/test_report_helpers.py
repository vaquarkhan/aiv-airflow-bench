# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.report_utils import summarize_sales


def test_summarize_sales_runs():
    summarize_sales([{"amount": "1"}])
    assert True


def test_summarize_sales_handles_empty():
    summarize_sales([])
    assert True
