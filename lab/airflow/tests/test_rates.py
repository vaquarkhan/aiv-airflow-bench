# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.rates import parse_rate


def test_parse_rate():
    assert parse_rate({"rate": "1.5"}) == 1.5
