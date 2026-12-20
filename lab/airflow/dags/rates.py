# SPDX-License-Identifier: Apache-2.0
"""Exchange rates."""
import json
import urllib.request


def parse_rate(payload):
    return float(payload["rate"])


def fetch_rate(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        return parse_rate(json.load(response))
