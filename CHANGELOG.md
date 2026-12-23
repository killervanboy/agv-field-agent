# Changelog

## [v1.0.0] - 2026-12-23
### Added
- Split out from `titan-pulse` into a dedicated industrial intralogistics repository.
- Standalone `agv_rag_demo.py` RAG fault-diagnosis prototype with low-temperature (`0.2`) grounding constraints.
- 20-case automated Eval suite (`eval/dataset.jsonl`, `eval/run_eval.py`) covering AGV rear-obstacle hard constraints, P0/P3 priority vs. battery/TOU charging rules, fault-code routing, and out-of-manual / prompt-injection rejection.
- GitHub Actions CI workflow (`.github/workflows/eval.yml`).
