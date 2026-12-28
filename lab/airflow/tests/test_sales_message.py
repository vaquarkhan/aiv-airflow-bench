# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.sales_message import sales_message


def test_sales_message():
    assert isinstance(sales_message(), str)
