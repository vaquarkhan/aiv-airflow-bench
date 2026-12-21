# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.nulls import missing_amount


def test_missing_amount():
    assert missing_amount({})
    assert not missing_amount({"amount": 3})
