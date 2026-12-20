# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.fast_summary import fast_total


def test_fast_total():
    assert fast_total([{"amount": "2"}, {"amount": "3"}]) == 5.0
