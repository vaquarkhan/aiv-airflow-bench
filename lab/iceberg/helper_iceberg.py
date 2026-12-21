# SPDX-License-Identifier: Apache-2.0
"""iceberg helper."""


def keep_iceberg(values):
    return [p for p in values if p > 0]
