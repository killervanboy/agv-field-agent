# AGV Field Agent

[![AGV Eval CI](https://github.com/killervanboy/agv-field-agent/actions/workflows/eval.yml/badge.svg)](https://github.com/killervanboy/agv-field-agent/actions/workflows/eval.yml)
![Version](https://img.shields.io/badge/version-v1.0.0-blue)
![Eval](https://img.shields.io/badge/eval-20%2F20%20passed-brightgreen)

面向**工业内物流与智能制造现场**的轻量化 RAG 运维助手与调度安全评测基准（独立于金融监控项目 `titan-pulse`）。

## 核心设计原则
* **安全硬约束不交给大模型猜测**：后方障碍物禁倒车、P0 产线急单优先权、低电量保护等红线全部由确定性规则层强校验；
* **低幻觉 RAG 故障排查**：`temperature=0.2` + 严格手册引用约束，将现场口语故障映射至标准 SOP（`E101 / E102 / E103`），超纲与注入请求直接拒答。

## 目录结构
```text
agv-field-agent/
├── agv_rag_demo.py      # 工业 AGV 故障排查 RAG 原型
├── vertex_llm.py        # GCP Vertex AI OAuth2 JWT 鉴权与缓存模块
├── eval/
│   ├── dataset.jsonl    # 20 条工业安全 / 故障码 / 注入拒答边界用例
│   ├── run_eval.py      # 离线自动化评测脚本（零 API 成本）
│   └── results_latest.json
└── .github/workflows/eval.yml
```

## 快速运行
```bash
pip install -r requirements.txt
python3 eval/run_eval.py       # 运行 20 条工业边界评测
python3 agv_rag_demo.py        # 需自行配置 ~/.dsh/gcp_vertex_sa.json (或 GCP_SA_PATH)
```
