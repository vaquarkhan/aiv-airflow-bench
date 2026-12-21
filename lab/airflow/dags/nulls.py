# SPDX-License-Identifier: Apache-2.0
"""Null checks."""


def missing_amount(row):
    return row.get("amount") is None
