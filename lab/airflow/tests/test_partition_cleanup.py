# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.partition_cleanup import cleanup_partitions


def test_cleanup_partitions():
    assert cleanup_partitions([1, -1]) == [1]
