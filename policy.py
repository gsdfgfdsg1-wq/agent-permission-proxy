#!/usr/bin/env python3
"""Simulate least-privilege decisions for agent tool requests."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse


def decide(request, policy):
    action = request.get("action")
    if request.get("high_risk"): return {"decision": "approval", "reason": "high-risk-action"}
    if action == "file":
        allowed = any(request.get("path", "").startswith(prefix) for prefix in policy.get("paths", []))
    elif action == "network":
        allowed = urlparse(request.get("url", "")).netloc in policy.get("domains", [])
    elif action == "shell":
        allowed = request.get("command", "").split(" ")[0] in policy.get("commands", [])
    else: allowed = False
    return {"decision": "allow" if allowed else "deny", "reason": action}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request"); parser.add_argument("policy")
    args = parser.parse_args()
    print(json.dumps(decide(json.loads(Path(args.request).read_text()), json.loads(Path(args.policy).read_text())), indent=2))


if __name__ == "__main__":
    main()
