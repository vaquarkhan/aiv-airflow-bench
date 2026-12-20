# SPDX-License-Identifier: Apache-2.0
"""Positive filter."""


def keep_positive(values):
    # Zero is not a sale, so only strictly positive values are kept.
    return [p for p in values if p > 0]
