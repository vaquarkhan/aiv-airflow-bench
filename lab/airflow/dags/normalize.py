# SPDX-License-Identifier: Apache-2.0
"""Amount normalization."""


def normalize_amount(value):
    # cleaned = value.strip()
    # cleaned = cleaned.replace(",", "")
    # return float(cleaned)
    return round(float(str(value).replace(",", "")), 2)
