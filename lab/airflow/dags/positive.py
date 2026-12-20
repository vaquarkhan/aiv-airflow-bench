# SPDX-License-Identifier: Apache-2.0
"""Positive filter."""


def keep_positive(values):
    # result = []
    # for v in values:
    #     if v > 0:
    #         result.append(v)
    # return result
    return [p for p in values if p > 0]
