
from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict, Mapping, Type

from .base import FinanceBaseAgent, FinanceAgentContext, FinanceAgentResult, RaidEntry
from quectosoft_finance.models.finance_activities import FinanceDomain, FINANCE_DOMAIN_ACTIVITIES
from quectosoft_finance.models.approval_policies import evaluate_approval_policy


class DomainFinanceAgent(FinanceBaseAgent):
    domain: FinanceDomain

    def __init__(self, name: str, domain: FinanceDomain):
        super().__init__(name=name)
        self.domain = domain

def run(self, ctx: FinanceAgentContext, objective: str, impact_band: str = "medium") -> FinanceAgentResult:
    if not objective:
        self.log_raid(
            RaidEntry(
                id=f"{self.domain.value}_empty_objective",
                category="issue",
                description=f"{self.domain.value} agent received empty objective",
                likelihood=2,
                impact=3,
                owner=self.name,
            )
        )
        return FinanceAgentResult(success=False, data={"error": "empty_objective"}, raid=self.raid)

    domain_map: Mapping[str, Any] = FINANCE_DOMAIN_ACTIVITIES[self.domain]
    workstreams = [
        {
            "name": section,
            "activities": list(activities),
        }
        for section, activities in domain_map.items()
    ]

    plan: Dict[str, Any] = {
        "domain": self.domain.value,
        "objective": objective,
        "impact_band": impact_band,
        "required_approval": evaluate_approval_policy(self.domain, impact_band),
        "workstreams": workstreams,
    }

    return FinanceAgentResult(success=True, data={"execution_plan": plan}, raid=self.raid)



class FPnAAgent(DomainFinanceAgent):
    role = "fpna"

    def __init__(self, name: str = "fpna_agent"):
        super().__init__(name=name, domain=FinanceDomain.FPNA)


class AccountingReportingAgent(DomainFinanceAgent):
    role = "accounting_reporting"

    def __init__(self, name: str = "accounting_reporting_agent"):
        super().__init__(name=name, domain=FinanceDomain.ACCOUNTING_REPORTING)


class RevenueManagementAgent(DomainFinanceAgent):
    role = "revenue_management"

    def __init__(self, name: str = "revenue_management_agent"):
        super().__init__(name=name, domain=FinanceDomain.REVENUE_MANAGEMENT)


class AccountsPayableAgent(DomainFinanceAgent):
    role = "accounts_payable"

    def __init__(self, name: str = "accounts_payable_agent"):
        super().__init__(name=name, domain=FinanceDomain.ACCOUNTS_PAYABLE)


class TreasuryAgent(DomainFinanceAgent):
    role = "treasury"

    def __init__(self, name: str = "treasury_agent"):
        super().__init__(name=name, domain=FinanceDomain.TREASURY)


class CostManagementAgent(DomainFinanceAgent):
    role = "cost_management"

    def __init__(self, name: str = "cost_management_agent"):
        super().__init__(name=name, domain=FinanceDomain.COST_MANAGEMENT)


class ProjectFinanceAgent(DomainFinanceAgent):
    role = "project_finance"

    def __init__(self, name: str = "project_finance_agent"):
        super().__init__(name=name, domain=FinanceDomain.PROJECT_FINANCE)


class PayrollAgent(DomainFinanceAgent):
    role = "payroll"

    def __init__(self, name: str = "payroll_agent"):
        super().__init__(name=name, domain=FinanceDomain.PAYROLL)


class ProcurementFinanceAgent(DomainFinanceAgent):
    role = "procurement_finance"

    def __init__(self, name: str = "procurement_finance_agent"):
        super().__init__(name=name, domain=FinanceDomain.PROCUREMENT_FINANCE)


class AssetManagementAgent(DomainFinanceAgent):
    role = "asset_management"

    def __init__(self, name: str = "asset_management_agent"):
        super().__init__(name=name, domain=FinanceDomain.ASSET_MANAGEMENT)


class TaxationAgent(DomainFinanceAgent):
    role = "taxation"

    def __init__(self, name: str = "taxation_agent"):
        super().__init__(name=name, domain=FinanceDomain.TAXATION)


class RiskControlsAgent(DomainFinanceAgent):
    role = "risk_controls"

    def __init__(self, name: str = "risk_controls_agent"):
        super().__init__(name=name, domain=FinanceDomain.RISK_CONTROLS)


class AuditAgent(DomainFinanceAgent):
    role = "audit"

    def __init__(self, name: str = "audit_agent"):
        super().__init__(name=name, domain=FinanceDomain.AUDIT)


class BusinessPartneringAgent(DomainFinanceAgent):
    role = "business_partnering"

    def __init__(self, name: str = "business_partnering_agent"):
        super().__init__(name=name, domain=FinanceDomain.BUSINESS_PARTNERING)


class FinOpsAgent(DomainFinanceAgent):
    role = "finops"

    def __init__(self, name: str = "finops_agent"):
        super().__init__(name=name, domain=FinanceDomain.FINOPS)


class CorporateFinanceAgent(DomainFinanceAgent):
    role = "corporate_finance"

    def __init__(self, name: str = "corporate_finance_agent"):
        super().__init__(name=name, domain=FinanceDomain.CORPORATE_FINANCE)


class FinancialSystemsAgent(DomainFinanceAgent):
    role = "financial_systems"

    def __init__(self, name: str = "financial_systems_agent"):
        super().__init__(name=name, domain=FinanceDomain.FINANCIAL_SYSTEMS)


AGENT_CLASS_MAP: Dict[FinanceDomain, Type[DomainFinanceAgent]] = {
    FinanceDomain.FPNA: FPnAAgent,
    FinanceDomain.ACCOUNTING_REPORTING: AccountingReportingAgent,
    FinanceDomain.REVENUE_MANAGEMENT: RevenueManagementAgent,
    FinanceDomain.ACCOUNTS_PAYABLE: AccountsPayableAgent,
    FinanceDomain.TREASURY: TreasuryAgent,
    FinanceDomain.COST_MANAGEMENT: CostManagementAgent,
    FinanceDomain.PROJECT_FINANCE: ProjectFinanceAgent,
    FinanceDomain.PAYROLL: PayrollAgent,
    FinanceDomain.PROCUREMENT_FINANCE: ProcurementFinanceAgent,
    FinanceDomain.ASSET_MANAGEMENT: AssetManagementAgent,
    FinanceDomain.TAXATION: TaxationAgent,
    FinanceDomain.RISK_CONTROLS: RiskControlsAgent,
    FinanceDomain.AUDIT: AuditAgent,
    FinanceDomain.BUSINESS_PARTNERING: BusinessPartneringAgent,
    FinanceDomain.FINOPS: FinOpsAgent,
    FinanceDomain.CORPORATE_FINANCE: CorporateFinanceAgent,
    FinanceDomain.FINANCIAL_SYSTEMS: FinancialSystemsAgent,
}
