
from __future__ import annotations

from enum import Enum
from typing import Dict, Mapping

from quectosoft_finance.models.finance_activities import FinanceDomain


class ApproverRole(str, Enum):
    TEAM_LEAD = "team_lead"
    FINANCE_MANAGER = "finance_manager"
    VP_FINANCE = "vp_finance"
    CFO = "cfo"
    BOARD = "board"


SEVERITY_ORDER = ("low", "medium", "high", "critical")


DEFAULT_THRESHOLDS: Mapping[str, ApproverRole] = {
    "low": ApproverRole.FINANCE_MANAGER,
    "medium": ApproverRole.VP_FINANCE,
    "high": ApproverRole.CFO,
    "critical": ApproverRole.BOARD,
}


APPROVAL_THRESHOLDS: Mapping[FinanceDomain, Mapping[str, ApproverRole]] = {
    FinanceDomain.FPNA: DEFAULT_THRESHOLDS,
    FinanceDomain.ACCOUNTING_REPORTING: DEFAULT_THRESHOLDS,
    FinanceDomain.REVENUE_MANAGEMENT: DEFAULT_THRESHOLDS,
    FinanceDomain.ACCOUNTS_PAYABLE: DEFAULT_THRESHOLDS,
    FinanceDomain.TREASURY: {
        "low": ApproverRole.VP_FINANCE,
        "medium": ApproverRole.CFO,
        "high": ApproverRole.CFO,
        "critical": ApproverRole.BOARD,
    },
    FinanceDomain.COST_MANAGEMENT: DEFAULT_THRESHOLDS,
    FinanceDomain.PROJECT_FINANCE: DEFAULT_THRESHOLDS,
    FinanceDomain.PAYROLL: DEFAULT_THRESHOLDS,
    FinanceDomain.PROCUREMENT_FINANCE: DEFAULT_THRESHOLDS,
    FinanceDomain.ASSET_MANAGEMENT: DEFAULT_THRESHOLDS,
    FinanceDomain.TAXATION: {
        "low": ApproverRole.FINANCE_MANAGER,
        "medium": ApproverRole.VP_FINANCE,
        "high": ApproverRole.CFO,
        "critical": ApproverRole.BOARD,
    },
    FinanceDomain.RISK_CONTROLS: {
        "low": ApproverRole.VP_FINANCE,
        "medium": ApproverRole.CFO,
        "high": ApproverRole.CFO,
        "critical": ApproverRole.BOARD,
    },
    FinanceDomain.AUDIT: DEFAULT_THRESHOLDS,
    FinanceDomain.BUSINESS_PARTNERING: DEFAULT_THRESHOLDS,
    FinanceDomain.FINOPS: {
        "low": ApproverRole.FINANCE_MANAGER,
        "medium": ApproverRole.VP_FINANCE,
        "high": ApproverRole.CFO,
        "critical": ApproverRole.BOARD,
    },
    FinanceDomain.CORPORATE_FINANCE: {
        "low": ApproverRole.VP_FINANCE,
        "medium": ApproverRole.CFO,
        "high": ApproverRole.CFO,
        "critical": ApproverRole.BOARD,
    },
    FinanceDomain.FINANCIAL_SYSTEMS: DEFAULT_THRESHOLDS,
}


def _normalize_impact_band(band: str) -> str:
    b = (band or "medium").lower().strip()
    if b not in SEVERITY_ORDER:
        return "medium"
    return b


def evaluate_approval_policy(domain: FinanceDomain, impact_band: str) -> Dict[str, object]:
    """Return primary approver and escalation chain for a given domain and impact band."""

    band = _normalize_impact_band(impact_band)
    thresholds = APPROVAL_THRESHOLDS.get(domain, DEFAULT_THRESHOLDS)
    primary = thresholds[band]

    start_idx = SEVERITY_ORDER.index(band)
    escalation_chain = []
    seen = set()
    for sev in SEVERITY_ORDER[start_idx:]:
        role = thresholds[sev]
        if role not in seen:
            seen.add(role)
            escalation_chain.append(role.value)

    return {
        "impact_band": band,
        "primary_approver_role": primary.value,
        "escalation_chain": escalation_chain,
    }
