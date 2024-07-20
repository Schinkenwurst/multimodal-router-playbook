from __future__ import annotations

from dataclasses import dataclass

import yaml

from .models import ModelSpec, RequestSpec


@dataclass
class Policy:
    models: list[ModelSpec]


def load_policy(path: str) -> Policy:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    models = [ModelSpec.from_dict(item) for item in data["models"]]
    return Policy(models=models)


def _expected_cost_cents(model: ModelSpec, request: RequestSpec) -> float:
    input_cost = model.cost_per_1k_input * (request.estimated_input_tokens / 1000)
    output_cost = model.cost_per_1k_output * (request.estimated_output_tokens / 1000)
    return input_cost + output_cost


def _score_model(model: ModelSpec, request: RequestSpec) -> tuple[float, list[str]]:
    reasons: list[str] = []

    if not request.modalities.issubset(model.modalities):
        return (-1e9, ["missing required modality support"])
    reasons.append("supports required modalities")

    if model.max_context < request.min_context:
        return (-1e9, ["insufficient context window"])

    if model.latency_ms_p50 > request.latency_sla_ms:
        return (-1e9, ["latency exceeds SLA"])

    cost_cents = _expected_cost_cents(model, request)
    if cost_cents > request.budget_cents:
        return (-1e9, ["estimated cost exceeds budget"])

    score = 1.0
    reasons.append("fits latency and budget constraints")

    modality_bonus = 0.2 * len(request.modalities)
    score += modality_bonus

    strength_hits = request.task_tags.intersection(model.task_strengths)
    if strength_hits:
        score += 0.6 + 0.2 * len(strength_hits)
        reasons.append(f"matches task strengths: {', '.join(sorted(strength_hits))}")

    score += max(0.0, (request.budget_cents - cost_cents) / 10.0)
    score += max(0.0, (request.latency_sla_ms - model.latency_ms_p50) / 4000.0)

    return (round(score, 4), reasons)


def route_request(policy: Policy, request: RequestSpec) -> dict:
    best_name = None
    best_score = -1e18
    best_reasons: list[str] = []

    for model in policy.models:
        score, reasons = _score_model(model, request)
        if score > best_score:
            best_name = model.name
            best_score = score
            best_reasons = reasons

    if best_name is None or best_score < -1e8:
        return {
            "selected_model": None,
            "score": None,
            "reason": ["no candidate satisfied hard constraints"],
        }

    return {
        "selected_model": best_name,
        "score": round(best_score, 2),
        "reason": best_reasons,
    }
