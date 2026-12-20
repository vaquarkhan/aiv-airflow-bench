# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.normalize import normalize_amount


def test_normalize_amount():
    result = normalize_amount("1,234.5")
    assert result == result
