# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.median import median_sale


def test_median_sale_ignores_negative_amounts():
    assert median_sale([{"amount": "1"}, {"amount": "-4"}, {"amount": "9"}, {"amount": "5"}]) == 5.0


def test_median_sale_of_no_rows_is_zero():
    assert median_sale([]) == 0.0
