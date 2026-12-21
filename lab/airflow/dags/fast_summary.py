# SPDX-License-Identifier: Apache-2.0
"""Fast summaries."""
import polars as pl


def fast_total(rows):
    return float(pl.DataFrame(rows)["amount"].cast(pl.Float64).sum())
