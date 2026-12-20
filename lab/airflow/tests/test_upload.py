# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.upload import auth_header


def test_auth_header():
    assert auth_header()["Authorization"].startswith("Bearer ")
