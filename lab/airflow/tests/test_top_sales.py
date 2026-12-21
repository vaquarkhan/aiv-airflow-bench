# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.top_sales import top_sales


def test_top_sales():
    assert top_sales([{"amount": "9"}, {"amount": "1"}, {"amount": "5"}], 2) == [5.0, 9.0]
