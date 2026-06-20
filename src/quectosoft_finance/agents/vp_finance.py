
from __future__ import annotations

from typing import Any, Dict

from .base import FinanceBaseAgent, FinanceAgentContext, FinanceAgentResult, RaidEntry
from quectosoft_finance.models.finance_activities import FinanceDomain
from quectosoft_finance.models.approval_policies import evaluate_approval_policy


class VPFinanceAgent(FinanceBaseAgent):
    role = "vp_finance"

    def run(self, ctx: FinanceAgentContext, objective: str, impact_band: str = "medium") -> FinanceAgentResult:
        if not objective:
            self.log_raid(
                RaidEntry(
                    id="vp_finance_empty_objective",
                    category="issue",
                    description="VP Finance received empty objective",
                    likelihood=2,
                    impact=3,
                    owner=self.name,
                )
            )
            return FinanceAgentResult(success=False, data={"error": "empty_objective"}, raid=self.raid)

        plan: Dict[str, Any] = {
            "objective": objective,
            "tracks": [
                "treasury",
                "payables",
                "receivables",
                "payroll",
                "fpna",
                "compliance",
            ],
            "impact_band": impact_band,
            "required_approval": evaluate_approval_policy(FinanceDomain.FPNA, impact_band),
        }

        return FinanceAgentResult(success=True, data={"execution_plan": plan}, raid=self.raid)
