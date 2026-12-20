# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.report_utils import max_sale


def test_max_sale():
    assert max_sale([{"amount": "3"}, {"amount": "7"}]) == 7.0
