#!/usr/bin/env python3
"""Gemini API helper for the muse-ai-bridge skill.

The API key never appears in this file. It is registered through Muse's
secure entry as a custom connector (host: generativelanguage.googleapis.com,
x-goog-api-key header); the dynamic_credentials proxy swaps in the real key
only on approved requests to that host.

Usage:
  gemini.py models
  gemini.py generate <model> "<prompt>"
"""
import json
import re
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://generativelanguage.googleapis.com/v1beta"


def call(path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method="POST" if data else "GET")
    req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, provider="gemini")
    with urllib.request.urlopen(req, timeout=120) as resp:
        return read_json_response(resp)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "models":
        out = call("/models")
        for m in out.get("models", []):
            print(m.get("name", ""))
    elif cmd == "generate" and len(sys.argv) >= 4:
        model, prompt = sys.argv[2], sys.argv[3]
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", model):
            print("invalid model name"); return 2
        out = call(f"/models/{model}:generateContent", {
            "contents": [{"parts": [{"text": prompt}]}],
        })
        parts = out["candidates"][0]["content"]["parts"]
        print("".join(p.get("text", "") for p in parts))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
