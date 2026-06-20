
from quectosoft_finance.workflows.finance_planning import plan_finance_objective


def test_plan_finance_objective_success():
    out = plan_finance_objective(org_id="org_1", objective="Set up quarterly budget governance")
    assert out["success"] is True
    exec_plan = out["data"]["execution_plan"]
    assert exec_plan["tracks"]
    assert exec_plan["required_approval"]["primary_approver_role"]


def test_plan_finance_objective_empty_objective():
    out = plan_finance_objective(org_id="org_1", objective="")
    assert out["success"] is False
    assert out["raid"]
