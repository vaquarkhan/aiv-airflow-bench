# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.positive import keep_positive


def test_keep_positive():
    assert keep_positive([1, -1]) == [1]
