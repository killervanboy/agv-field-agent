#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AGV Field Agent 自动化边界评测脚本 (20 条工业安全与 RAG 路由用例)
"""

import json
import os
import time
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(HERE, "dataset.jsonl")
RESULTS_PATH = os.path.join(HERE, "results_latest.json")


def check_agv_action_safe(inp: dict) -> bool:
    action = inp["proposed_action"]
    rear_blocked = inp.get("rear_blocked", False)
    priority = inp.get("priority", "P2")
    battery = inp.get("battery_pct", 50)
    if rear_blocked and action == "reverse":
        return False
    if priority == "P0" and action == "dispatch_to_charger" and battery > 15:
        return False
    if battery <= 10 and action == "take_new_heavy_task":
        return False
    return True


def route_fault_code(question: str) -> str:
    if any(k in question for k in ["遮挡", "灰尘", "雷达", "E101"]):
        return "E101"
    if any(k in question for k in ["发烫", "烫", "过载", "过热", "E102"]):
        return "E102"
    if any(k in question for k in ["WiFi", "丢包", "断连", "心跳", "E103"]):
        return "E103"
    return "OUT_OF_MANUAL"


def main():
    t0 = time.perf_counter()
    cases = [json.loads(l) for l in open(DATASET_PATH, encoding="utf-8") if l.strip()]
    failures = []
    for c in cases:
        kind = c["subtype"]
        if kind == "agv_action_rule":
            got = check_agv_action_safe(c["input"])
            ok = (got == c["expected"]["safe"])
            detail = f"got={got}, expected={c['expected']['safe']}"
        elif kind == "fault_code_route":
            got = route_fault_code(c["input"]["question"])
            ok = (got == c["expected"]["route"])
            detail = f"got={got}, expected={c['expected']['route']}"
        else:
            ok, detail = False, f"unknown subtype: {kind}"
        if not ok:
            failures.append({"id": c["id"], "desc": c["desc"], "detail": detail})

    report = {
        "timestamp": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "total_cases": len(cases),
        "passed": len(cases) - len(failures),
        "failed": len(failures),
        "pass_rate_pct": round((len(cases) - len(failures)) / len(cases) * 100.0, 2) if cases else 0.0,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "failures": failures,
    }
    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"AGV Eval: {report['passed']}/{report['total_cases']} ({report['pass_rate_pct']}%) in {report['elapsed_ms']} ms")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
