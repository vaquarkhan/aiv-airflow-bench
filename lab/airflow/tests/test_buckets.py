# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.buckets import bucket_0


def test_bucket_0():
    assert bucket_0([2, 0])["dropped"] == 1
