# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.access import can_view


def test_viewer_cannot_view():
    assert not can_view("viewer")
