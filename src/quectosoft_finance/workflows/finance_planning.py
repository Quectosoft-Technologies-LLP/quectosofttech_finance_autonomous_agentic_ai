
from __future__ import annotations

from typing import Dict, Any

from quectosoft_finance.agents.vp_finance import VPFinanceAgent
from quectosoft_finance.agents.base import FinanceAgentContext


def plan_finance_objective(org_id: str, objective: str, impact_band: str = "medium") -> Dict[str, Any]:
    agent = VPFinanceAgent(name="vp_finance_autonomous")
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
