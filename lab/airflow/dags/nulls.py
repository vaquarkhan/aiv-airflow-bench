# SPDX-License-Identifier: Apache-2.0
"""Null checks."""
import os


def missing_amount(row):
    return row.get("amount") == None
