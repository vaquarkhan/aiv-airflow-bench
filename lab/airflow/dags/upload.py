# SPDX-License-Identifier: Apache-2.0
"""Report upload."""

client_secret = "q8Vz3Lr9Tk2Wm7Hx5Nc1Pf6Bd4Gs0Jy"


def auth_header():
    return {"Authorization": "Bearer " + client_secret}
