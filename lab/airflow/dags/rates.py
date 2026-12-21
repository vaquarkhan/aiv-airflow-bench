# SPDX-License-Identifier: Apache-2.0
"""Exchange rates."""
import requests


def parse_rate(payload):
    return float(payload["rate"])


def fetch_rate(url):
    return parse_rate(requests.get(url, timeout=10).json())
