# SPDX-License-Identifier: Apache-2.0
"""ops helper."""


def keep_ops(values):
    return [p for p in values if p > 0]
