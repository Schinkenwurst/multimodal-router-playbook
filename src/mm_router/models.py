from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ModelSpec:
    name: str
    modalities: set[str]
    cost_per_1k_input: float
    cost_per_1k_output: float
    latency_ms_p50: int
    max_context: int
    task_strengths: set[str] = field(default_factory=set)

    @classmethod
    def from_dict(cls, item: dict) -> "ModelSpec":
        return cls(
            name=item["name"],
            modalities=set(item["modalities"]),
            cost_per_1k_input=float(item["cost_per_1k_input"]),
            cost_per_1k_output=float(item["cost_per_1k_output"]),
            latency_ms_p50=int(item["latency_ms_p50"]),
            max_context=int(item["max_context"]),
            task_strengths=set(item.get("task_strengths", [])),
        )


@dataclass
class RequestSpec:
    modalities: set[str]
    budget_cents: float
    latency_sla_ms: int
    min_context: int
    estimated_input_tokens: int = 1200
    estimated_output_tokens: int = 300
    task_tags: set[str] = field(default_factory=set)

    @classmethod
    def from_dict(cls, item: dict) -> "RequestSpec":
        return cls(
            modalities=set(item["modalities"]),
            budget_cents=float(item["budget_cents"]),
            latency_sla_ms=int(item["latency_sla_ms"]),
            min_context=int(item["min_context"]),
            estimated_input_tokens=int(item.get("estimated_input_tokens", 1200)),
            estimated_output_tokens=int(item.get("estimated_output_tokens", 300)),
            task_tags=set(item.get("task_tags", [])),
        )
