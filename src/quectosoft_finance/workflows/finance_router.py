
from __future__ import annotations

from typing import Any, Dict

from quectosoft_finance.agents.base import FinanceAgentContext
from quectosoft_finance.models.finance_activities import FinanceDomain
from quectosoft_finance.agents.domain_agents import AGENT_CLASS_MAP


def route_finance_request(org_id: str, domain: str, objective: str, impact_band: str = "medium") -> Dict[str, Any]:
    try:
        dom = FinanceDomain(domain)
    except ValueError:
        return {
            "success": False,
            "data": {"error": "invalid_domain", "domain": domain},
            "raid": [],
        }

    agent_cls = AGENT_CLASS_MAP[dom]
    agent = agent_cls()

    ctx = FinanceAgentContext(org_id=org_id, project_id=None, actor="system")
    result = agent.run(ctx, objective, impact_band=impact_band)

    return {
        "success": result.success,
        "data": result.data,
        "raid": [
            {
                "id": r.id,
                "category": r.category,
                "description": r.description,
                "score": r.score,
                "level": r.level,
            }
            for r in result.raid
        ],
    }
