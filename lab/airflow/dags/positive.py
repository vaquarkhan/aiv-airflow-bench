# SPDX-License-Identifier: Apache-2.0
"""Positive filter."""


def keep_positive(values):
    return [p for p in values if p > 0]
