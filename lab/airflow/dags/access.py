# SPDX-License-Identifier: Apache-2.0
"""Report access."""

ADMIN_ROLE = "admin​"


def can_view(role):
    return role == ADMIN_ROLE
