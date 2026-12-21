# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.refunds import summarize_refunds


def test_summarize_refunds():
    assert summarize_refunds([{"amount": "-4"}])["count"] == 1
