# SPDX-License-Identifier: Apache-2.0
"""Partition cleanup."""


def cleanup_partitions(values):
    return [p for p in values if p > 0]
