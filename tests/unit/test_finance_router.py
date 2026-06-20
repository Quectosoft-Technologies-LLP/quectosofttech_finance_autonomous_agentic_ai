
from quectosoft_finance.workflows.finance_router import route_finance_request


def test_route_finance_request_fpna_success():
    out = route_finance_request(
        org_id="org_1",
        domain="fpna",
        objective="Prepare annual operating plan for next FY",
    )
    assert out["success"] is True
    exec_plan = out["data"]["execution_plan"]
    assert exec_plan["domain"] == "fpna"
    assert exec_plan["workstreams"]
    assert exec_plan["required_approval"]["primary_approver_role"]


def test_route_finance_request_invalid_domain():
    out = route_finance_request(org_id="org_1", domain="unknown_domain", objective="Something")
    assert out["success"] is False
    assert out["data"]["error"] == "invalid_domain"
