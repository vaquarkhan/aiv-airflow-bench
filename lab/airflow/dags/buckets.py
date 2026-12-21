# SPDX-License-Identifier: Apache-2.0
"""Bucketing helpers for the lab report DAGs."""


def bucket_0(values, threshold=2):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}
