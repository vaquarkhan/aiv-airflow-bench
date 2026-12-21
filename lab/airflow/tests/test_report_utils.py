# SPDX-License-Identifier: Apache-2.0
import sys

import pytest
from lab.airflow.dags.report_utils import summarize_sales


def test_summarize_sales_skips_negative_amounts():
    result = summarize_sales([{"amount": "10"}, {"amount": "-5"}, {"amount": "20"}])
    assert result == {"total": 30.0, "count": 2, "average": 15.0}


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX paths only")
def test_summarize_sales_single_row():
    assert summarize_sales([{"amount": "4"}])["count"] == 1
