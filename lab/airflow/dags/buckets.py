# SPDX-License-Identifier: Apache-2.0
"""Bucketing helpers for the lab report DAGs."""


def bucket_0(values, threshold=2):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_1(values, threshold=3):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_2(values, threshold=4):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_3(values, threshold=5):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_4(values, threshold=6):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_5(values, threshold=7):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_6(values, threshold=8):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_7(values, threshold=9):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_8(values, threshold=10):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}


def bucket_9(values, threshold=11):
    kept = [v for v in values if v >= threshold]
    dropped = len(values) - len(kept)
    return {"kept": kept, "dropped": dropped, "threshold": threshold}
