
from __future__ import annotations

from enum import Enum
from typing import Dict, List, Mapping


class FinanceDomain(str, Enum):
    FPNA = "fpna"
    ACCOUNTING_REPORTING = "accounting_reporting"
    REVENUE_MANAGEMENT = "revenue_management"
    ACCOUNTS_PAYABLE = "accounts_payable"
    TREASURY = "treasury"
    COST_MANAGEMENT = "cost_management"
    PROJECT_FINANCE = "project_finance"
    PAYROLL = "payroll"
    PROCUREMENT_FINANCE = "procurement_finance"
    ASSET_MANAGEMENT = "asset_management"
    TAXATION = "taxation"
    RISK_CONTROLS = "risk_controls"
    AUDIT = "audit"
    BUSINESS_PARTNERING = "business_partnering"
    FINOPS = "finops"
    CORPORATE_FINANCE = "corporate_finance"
    FINANCIAL_SYSTEMS = "financial_systems"


FINANCE_DOMAIN_ACTIVITIES: Mapping[FinanceDomain, Mapping[str, List[str]]] = {
    FinanceDomain.FPNA: {
        "Strategic Planning": [
            "Annual operating plan preparation",
            "Long-range financial planning",
            "Business unit financial planning",
            "Growth and expansion modeling",
            "M&A financial evaluation",
        ],
        "Budgeting": [
            "Annual budget creation",
            "Department-wise budget allocation",
            "Project budget planning",
            "CapEx budgeting",
            "OpEx budgeting",
            "Budget revisions and reforecasting",
        ],
        "Forecasting": [
            "Revenue forecasting",
            "Cost forecasting",
            "Cash flow forecasting",
            "Resource utilization forecasting",
            "Headcount forecasting",
            "Profitability forecasting",
        ],
        "Financial Analysis": [
            "Variance analysis",
            "Trend analysis",
            "Scenario modeling",
            "What-if analysis",
            "Profitability analysis",
            "Cost-benefit analysis",
        ],
    },
    FinanceDomain.ACCOUNTING_REPORTING: {
        "General Accounting": [
            "Journal entry processing",
            "General ledger maintenance",
            "Chart of accounts management",
            "Period-end closing",
        ],
        "Financial Reporting": [
            "P&L preparation",
            "Balance sheet preparation",
            "Cash flow statements",
            "Management reporting",
            "Board and investor reporting",
        ],
        "Consolidation": [
            "Multi-entity consolidation",
            "Intercompany reconciliation",
            "Currency translation",
            "Global financial consolidation",
        ],
        "Compliance Reporting": [
            "Statutory financial statements",
            "Regulatory filings",
            "Tax reporting",
            "Audit reporting",
        ],
    },
    FinanceDomain.REVENUE_MANAGEMENT: {
        "Revenue Recognition": [
            "Software revenue recognition",
            "SaaS subscription revenue accounting",
            "Managed services revenue accounting",
            "Professional services revenue accounting",
            "Deferred revenue management",
            "Contract accounting",
        ],
        "Billing & Invoicing": [
            "Customer invoice generation",
            "Subscription billing",
            "Usage-based billing",
            "Milestone billing",
            "Contract billing",
            "Credit note management",
        ],
        "Collections": [
            "Accounts receivable management",
            "Customer payment tracking",
            "Collections follow-up",
            "Bad debt management",
            "Aging analysis",
        ],
    },
    FinanceDomain.ACCOUNTS_PAYABLE: {
        "Vendor Management": [
            "Vendor onboarding",
            "Vendor master maintenance",
            "Vendor payment setup",
        ],
        "Invoice Processing": [
            "Invoice verification",
            "Purchase order matching",
            "Expense validation",
            "Approval workflow management",
        ],
        "Payments": [
            "Vendor payments",
            "International payments",
            "Employee reimbursements",
            "Recurring payment management",
            "Payment reconciliation",
        ],
    },
    FinanceDomain.TREASURY: {
        "Cash Management": [
            "Bank account management",
            "Cash positioning",
            "Liquidity management",
            "Working capital management",
        ],
        "Treasury Operations": [
            "Fund transfers",
            "Foreign exchange management",
            "Hedging activities",
            "Investment management",
            "Debt management",
        ],
        "Banking Relationships": [
            "Bank negotiations",
            "Credit facility management",
            "Corporate banking coordination",
        ],
    },
    FinanceDomain.COST_MANAGEMENT: {
        "Cost Tracking": [
            "Infrastructure cost tracking",
            "Cloud cost monitoring",
            "Software licensing cost tracking",
            "Employee cost tracking",
            "Vendor cost tracking",
        ],
        "Cost Optimization": [
            "Cloud spend optimization",
            "Resource utilization optimization",
            "Cost reduction initiatives",
            "Vendor contract optimization",
        ],
        "Allocation": [
            "Cost center management",
            "Shared service allocation",
            "Project cost allocation",
            "Department cost allocation",
        ],
    },
    FinanceDomain.PROJECT_FINANCE: {
        "Project Governance": [
            "Project budgeting",
            "Project profitability tracking",
            "Resource cost tracking",
            "Milestone financial tracking",
        ],
        "Delivery Finance": [
            "T&M project tracking",
            "Fixed-price project profitability",
            "Managed service profitability",
            "Utilization analysis",
        ],
        "Controls": [
            "Change request financial assessment",
            "Scope impact analysis",
            "Revenue leakage prevention",
        ],
    },
    FinanceDomain.PAYROLL: {
        "Payroll Processing": [
            "Salary processing",
            "Bonus calculations",
            "Incentive management",
            "Overtime calculations",
        ],
        "Employee Benefits": [
            "Insurance accounting",
            "Retirement fund accounting",
            "Stock option accounting",
            "Leave encashment accounting",
        ],
        "Reimbursements": [
            "Travel expenses",
            "Business expenses",
            "Corporate card reconciliation",
        ],
    },
    FinanceDomain.PROCUREMENT_FINANCE: {
        "Purchase Governance": [
            "Purchase requisition review",
            "Purchase order approvals",
            "Budget validation",
        ],
        "Contract Finance": [
            "Software contract review",
            "SaaS subscription review",
            "Vendor contract financial evaluation",
        ],
        "Asset Procurement": [
            "Hardware procurement finance",
            "Infrastructure procurement finance",
            "Technology investment analysis",
        ],
    },
    FinanceDomain.ASSET_MANAGEMENT: {
        "Fixed Asset Accounting": [
            "Asset capitalization",
            "Asset tagging",
            "Asset depreciation",
            "Asset disposal accounting",
        ],
        "IT Asset Finance": [
            "Servers",
            "Data center equipment",
            "Laptops and desktops",
            "Network equipment",
            "Software licenses",
        ],
    },
    FinanceDomain.TAXATION: {
        "Direct Taxes": [
            "Corporate income tax",
            "Transfer pricing",
            "Tax planning",
            "Tax compliance",
        ],
        "Indirect Taxes": [
            "GST/VAT management",
            "Input tax credit management",
            "Tax return filing",
        ],
        "International Taxation": [
            "Cross-border transactions",
            "Permanent establishment analysis",
            "Withholding tax management",
        ],
    },
    FinanceDomain.RISK_CONTROLS: {
        "Financial Risk Management": [
            "Credit risk assessment",
            "Foreign exchange risk",
            "Liquidity risk",
            "Market risk monitoring",
        ],
        "Internal Controls": [
            "Segregation of duties",
            "Approval controls",
            "Financial governance",
            "Policy compliance",
        ],
        "Fraud Prevention": [
            "Fraud detection",
            "Exception monitoring",
            "Investigation support",
        ],
    },
    FinanceDomain.AUDIT: {
        "Internal Audit": [
            "Process audits",
            "Compliance audits",
            "Control effectiveness reviews",
        ],
        "External Audit": [
            "Auditor coordination",
            "Audit evidence preparation",
            "Financial statement audits",
        ],
        "Regulatory Audit": [
            "Tax audits",
            "Statutory audits",
            "Industry-specific audits",
        ],
    },
    FinanceDomain.BUSINESS_PARTNERING: {
        "Leadership Support": [
            "CFO reporting",
            "Executive financial insights",
            "Strategic decision support",
        ],
        "Department Support": [
            "HR finance partnering",
            "Sales finance partnering",
            "Engineering finance partnering",
            "Operations finance partnering",
        ],
        "Investment Decisions": [
            "ROI analysis",
            "NPV analysis",
            "Business case evaluation",
        ],
    },
    FinanceDomain.FINOPS: {
        "Cloud Cost Management": [
            "AWS cost optimization",
            "Azure cost optimization",
            "GCP cost optimization",
        ],
        "Subscription Economics": [
            "Customer acquisition cost (CAC)",
            "Lifetime value (LTV)",
            "Gross margin analysis",
            "Churn impact analysis",
        ],
        "Unit Economics": [
            "Cost per customer",
            "Cost per transaction",
            "Cost per workload",
        ],
    },
    FinanceDomain.CORPORATE_FINANCE: {
        "Capital Management": [
            "Equity financing",
            "Debt financing",
            "Fundraising support",
        ],
        "Investor Relations": [
            "Investor reporting",
            "Financial presentations",
            "Due diligence support",
        ],
        "Corporate Development": [
            "Acquisition evaluations",
            "Divestiture analysis",
            "Partnership evaluations",
        ],
    },
    FinanceDomain.FINANCIAL_SYSTEMS: {
        "ERP Management": [
            "SAP Finance",
            "Oracle Finance",
            "NetSuite",
            "Microsoft Dynamics",
        ],
        "Financial Automation": [
            "Accounts payable automation",
            "Revenue automation",
            "Reporting automation",
            "Reconciliation automation",
        ],
        "Data Governance": [
            "Financial master data management",
            "Data quality controls",
            "Financial analytics platforms",
        ],
    },
}
