from mm_router.models import RequestSpec
from mm_router.policy import load_policy, route_request


def test_route_request_returns_model() -> None:
    policy = load_policy("configs/policy.yaml")
    request = RequestSpec.from_dict(
        {
            "modalities": ["text", "image"],
            "budget_cents": 3.0,
            "latency_sla_ms": 1800,
            "min_context": 32000,
            "task_tags": ["ocr"],
        }
    )

    result = route_request(policy, request)
    assert result["selected_model"] is not None
