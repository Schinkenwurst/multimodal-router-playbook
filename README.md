# Multimodal Router Playbook

A lightweight routing baseline for multimodal LLM production systems.

`multimodal-router-playbook` helps choose the best model per request by balancing:
- modality coverage
- latency SLA
- token budget
- context-window requirements
- task strengths (reasoning, OCR, chart understanding, transcription)

This project is designed as a practical research-to-production bridge for M.Sc. work in multimodal systems.

## Why this project

Recent multimodal stacks usually combine several APIs and open models. Static model selection wastes cost and hurts reliability. This project provides a transparent policy layer that is easy to inspect and adapt.

## Features

- YAML-based model registry and routing rules
- Deterministic scoring with explainable reasons
- Hard constraints for modalities, latency, and context
- CLI for quick experiments and policy iteration

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .

mm-router --policy configs/policy.yaml --request-json '{"modalities":["text","image"],"budget_cents":3.5,"latency_sla_ms":2500,"min_context":32000,"task_tags":["ocr"]}'
```

## Example output

```json
{
  "selected_model": "qwen2.5-vl-72b-instruct",
  "score": 3.74,
  "reason": [
    "supports required modalities",
    "fits latency and budget constraints",
    "matches task strengths: ocr"
  ]
}
```

## Research ideas to extend

- Add online learning using request outcomes and user feedback.
- Add uncertainty-aware fallback chains.
- Integrate live provider pricing and queue pressure.

## Project structure

- `src/mm_router/models.py`: schema definitions.
- `src/mm_router/policy.py`: scoring logic and model selection.
- `src/mm_router/cli.py`: command-line interface.
- `configs/policy.yaml`: baseline policy for experiments.

## License

MIT

## Roadmap

- Online policy adaptation from request outcomes
- Provider-health-aware fallback rules
- Per-task latency/cost analytics
