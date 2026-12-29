"""Pure-Python People Analytics & Statistical Testing Engine for IBM HR Attrition."""

from .hr_attrition_engine import (
    HR_VERIFIED_STATS,
    HYPOTHESIS_TESTS_SUMMARY,
    compute_confidence_interval_and_z,
    compute_one_proportion_z_test,
    score_employee_attrition_risk,
    simulate_clt_sampling_means,
)

__all__ = [
    "HR_VERIFIED_STATS",
    "HYPOTHESIS_TESTS_SUMMARY",
    "compute_confidence_interval_and_z",
    "compute_one_proportion_z_test",
    "score_employee_attrition_risk",
    "simulate_clt_sampling_means",
]
