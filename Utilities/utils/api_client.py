import time
import requests
from typing import Tuple, Optional

def post_json(url: str, payload: dict, headers: Optional[dict] = None, timeout: int = 30) -> Tuple[requests.Response, int]:
    t0 = time.monotonic_ns()
    resp = requests.post(url, json=payload, headers=headers or {}, timeout=timeout)
    elapsed_ms = int((time.monotonic_ns() - t0) / 1_000_000)
    return resp, elapsed_ms
