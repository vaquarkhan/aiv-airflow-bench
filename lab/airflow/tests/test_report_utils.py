# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.report_utils import summarize_sales


def test_summarize_sales_skips_negative_amounts():
    result = summarize_sales([{"amount": "10"}, {"amount": "-5"}, {"amount": "20"}])
    assert result == {"total": 30.0, "count": 2, "average": 15.0}


def test_summarize_sales_empty():
    assert summarize_sales([])["average"] == 0.0
