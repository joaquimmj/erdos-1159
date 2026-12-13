"""Small cached HTTP-JSON helper for the bibliographic APIs used in this sweep.

Usage: import fetch; fetch.get(url) -> parsed JSON (or None).
Cache directory: $W41_CACHE (default: ./cache next to this script; not committed).
"""
import hashlib
import json
import os
import subprocess
import time

CACHE = os.environ.get("W41_CACHE", os.path.join(os.path.dirname(__file__), "cache"))
os.makedirs(CACHE, exist_ok=True)
UA = "bibliography-research-script/0.1"


def get(url, sleep=1.2, retries=7):
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    path = os.path.join(CACHE, key + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    for attempt in range(retries):
        out = subprocess.run(["curl", "-s", "-m", "60", "-A", UA, url], capture_output=True, text=True).stdout
        try:
            data = json.loads(out)
        except Exception:
            time.sleep(sleep * (attempt + 2) * 2)
            continue
        if isinstance(data, dict) and str(data.get("code")) == "429":
            time.sleep(10 * (attempt + 1))
            continue
        with open(path, "w") as f:
            json.dump(data, f)
        time.sleep(sleep)
        return data
    return None
