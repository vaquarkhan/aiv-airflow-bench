# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.sales_dag import build_report, dag


def test_dag_id_and_report():
    assert dag.dag_id == "example_sales_report"
    assert build_report()["count"] == 1
