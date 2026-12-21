# SPDX-License-Identifier: Apache-2.0
"""airflow helper."""


def keep_airflow(values):
    return [p for p in values if p > 0]
