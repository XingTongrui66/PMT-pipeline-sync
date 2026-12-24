#!/usr/bin/env python3
"""从 PMT MCP 拉取指定 pipeline 的详情数据。

用法:
    python3 fetch_details.py <pipeline_ids.json> <output.json>

输入: pipeline_ids.json — 数组，如 [1108, 1112, 1113, ...]
输出: output.json — { "1108": { "name": "...", "painpoints": "...", "objective": "...", "scope": "..." }, ... }

数据源映射（PMT MCP detail action → 输出字段）：
    background_painpoints → painpoints  （背景和痛点，缺失时用 pipeline_description 兜底）
    objective             → objective   （目标）
    scope                 → scope       （范围）
    pipeline_name         → name        （名称）

环境变量:
    PMT_MCP_URL — PMT MCP 地址（默认 https://mcp.mcd.ai/foundation/ninja-pmt）
    PMT_API_KEY — x-planck-key 认证密钥
"""

import subprocess, json, time, sys, os

API_KEY = os.environ.get("PMT_API_KEY", "")
URL = os.environ.get("PMT_MCP_URL", "https://mcp.mcd.ai/foundation/ninja-pmt")

if not API_KEY:
    print("Error: PMT_API_KEY 环境变量未设置", file=sys.stderr)
    sys.exit(1)


def fetch_details(pipeline_ids, output_path):
    results = {}
    total = len(pipeline_ids)
    for i, pid in enumerate(pipeline_ids):
        payload = json.dumps({
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": "foundation.pmt.query-pipeline",
                "arguments": {"action": "detail", "pipeline_id": int(pid)}
            },
            "id": pid
        })
        cmd = [
            "curl", "-s", URL,
            "-H", f"x-planck-key: {API_KEY}",
            "-H", "Accept: application/json, text/event-stream",
            "-H", "Content-Type: application/json",
            "-d", payload
        ]
        try:
            out = subprocess.check_output(cmd, timeout=15).decode()
            for line in out.split('\n'):
                if line.startswith('data: '):
                    data = json.loads(line[6:])
                    text = data['result']['content'][0]['text']
                    detail = json.loads(text) if isinstance(text, str) else text
                    results[str(pid)] = {
                        'name': detail.get('pipeline_name', ''),
                        'painpoints': detail.get('background_painpoints', '') or detail.get('pipeline_description', ''),
                        'objective': detail.get('objective', ''),
                        'scope': detail.get('scope', ''),
                    }
                    break
        except Exception as e:
            print(f'Error {pid}: {e}', file=sys.stderr)
        if (i + 1) % 10 == 0:
            print(f'{i+1}/{total}', file=sys.stderr)
        time.sleep(0.05)

    with open(output_path, 'w') as f:
        json.dump(results, f, ensure_ascii=False)
    print(f'Done: {len(results)}/{total} pipelines → {output_path}', file=sys.stderr)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(f'Usage: {sys.argv[0]} <pipeline_ids.json> <output.json>')
        sys.exit(1)

    with open(sys.argv[1]) as f:
        ids = json.load(f)

    fetch_details(ids, sys.argv[2])