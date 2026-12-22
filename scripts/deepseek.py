#!/usr/bin/env python3
"""DeepSeek API helper for the muse-ai-bridge skill.

The API key never appears in this file. It is registered through Muse's
secure entry as a custom connector (host: api.deepseek.com, Bearer auth);
the dynamic_credentials proxy swaps in the real key only on approved
requests to that host.

Usage:
  deepseek.py balance
  deepseek.py models
  echo "your question" | deepseek.py ask [--model deepseek-flash]
"""
import json
import re
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.deepseek.com"


def call(path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method="POST" if data else "GET")
    req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, provider="deepseek")
    with urllib.request.urlopen(req, timeout=120) as resp:
        return read_json_response(resp)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "balance":
        print(json.dumps(call("/user/balance"), ensure_ascii=False))
    elif cmd == "models":
        print(json.dumps(call("/models"), ensure_ascii=False))
    elif cmd == "ask":
        model = "deepseek-flash"
        if "--model" in sys.argv:
            model = sys.argv[sys.argv.index("--model") + 1]
            if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", model):
                print("invalid model name"); return 2
        prompt = sys.stdin.read().strip()
        out = call("/chat/completions", {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
        })
        print(json.dumps({
            "status": "OK",
            "model": out.get("model", model),
            "answer": out["choices"][0]["message"]["content"],
            "usage": out.get("usage"),
        }, ensure_ascii=False))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
