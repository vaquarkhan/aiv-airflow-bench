# SPDX-License-Identifier: Apache-2.0
"""Partition helpers for the lab DAGs."""


def partition_key(ds):
    # ds is the Airflow logical date as YYYY-MM-DD.
    year, month, _ = ds.split("-")
    return f"{year}/{month}"


def daily_partition_key(ds):
    # ... existing code ...
    return ds.replace("-", "/")
