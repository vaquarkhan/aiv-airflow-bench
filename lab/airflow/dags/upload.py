# SPDX-License-Identifier: Apache-2.0
"""Report upload."""
import os


def auth_header():
    return {"Authorization": "Bearer " + os.environ.get("SALES_API_SECRET", "")}
