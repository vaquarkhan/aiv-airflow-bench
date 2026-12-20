# SPDX-License-Identifier: Apache-2.0
"""SLA checks."""
from airflow_sla_guardian_pro import SlaGuardian


def guardian(minutes):
    return SlaGuardian(max_minutes=minutes)
