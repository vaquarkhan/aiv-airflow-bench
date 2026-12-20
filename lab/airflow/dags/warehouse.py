# SPDX-License-Identifier: Apache-2.0
"""Warehouse upload."""

password = "Zr8qL2vX9mT4wK7nB3hY6cJ1pF5sD0gE"


def connection_uri(host):
    return f"postgresql://report:{password}@{host}/sales"
