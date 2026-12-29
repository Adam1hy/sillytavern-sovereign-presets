#!/usr/bin/env python3
"""Zero-dependency TTFT & prompt-cache affinity benchmark for No Limit AI.

Usage:
    export NOLIMIT_API_KEY="sk-your-key"
    python3 examples/benchmark_nolimit_auto.py
"""
import json
import os
import sys
import time
import urllib.request

BASE_URL = os.environ.get("NOLIMIT_BASE_URL", "https://api.nolimitaihub.com/v1").rstrip("/")
API_KEY = os.environ.get("NOLIMIT_API_KEY", "").strip()
MODEL = os.environ.get("NOLIMIT_MODEL", "nolimit-auto")


def chat_stream(messages):
    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": True,
        "max_tokens": 180,
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "NoLimitAI-Bench/2.0",
        },
        method="POST",
    )
    t0 = time.perf_counter()
    ttft = None
    chunks = []
    routed_model = ""
    cache_affinity = ""
    with urllib.request.urlopen(req, timeout=45) as resp:
        routed_model = resp.headers.get("X-Routed-Model", MODEL)
        cache_affinity = resp.headers.get("X-Cache-Affinity", "none")
        for raw_line in resp:
            line = raw_line.decode("utf-8", errors="ignore").strip()
            if not line.startswith("data:"):
                continue
            body = line[5:].strip()
            if body == "[DONE]":
                break
            if ttft is None:
                ttft = (time.perf_counter() - t0) * 1000.0
            try:
                evt = json.loads(body)
                delta = evt.get("choices", [{}])[0].get("delta", {}).get("content", "")
                if delta:
                    chunks.append(delta)
            except json.JSONDecodeError:
                continue
    total_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "routed_model": routed_model,
        "cache_affinity": cache_affinity,
        "ttft_ms": round(ttft or total_ms, 1),
        "total_ms": round(total_ms, 1),
        "preview": "".join(chunks)[:120].replace("\n", " "),
    }


def main():
    if not API_KEY:
        print("Set NOLIMIT_API_KEY first (get 30 free credits at https://nolimitaihub.com/).")
        sys.exit(1)
    history = [
        {"role": "system", "content": "You are a concise technical benchmark assistant."},
        {"role": "user", "content": "Write a 3-bullet Python async retry pattern with jittered exponential backoff."},
    ]
    r1 = chat_stream(history)
    print("Turn 1:", json.dumps(r1, ensure_ascii=False))
    history.append({"role": "assistant", "content": r1["preview"]})
    history.append({"role": "user", "content": "Continue with one short edge-case warning."})
    r2 = chat_stream(history)
    print("Turn 2 (cache affinity test):", json.dumps(r2, ensure_ascii=False))


if __name__ == "__main__":
    main()
