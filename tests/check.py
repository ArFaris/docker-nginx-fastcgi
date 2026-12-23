"""HTTP checks for a local Compose stack. No third-party packages required."""
import argparse
import json
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def fetch(path, method="GET"):
    request = Request("http://127.0.0.1:8080" + path, method=method)
    try:
        response = urlopen(request, timeout=6)
    except HTTPError as error:
        response = error
    with response:
        return response.status, response.read()


def check(outage):
    cases = [("/health", "GET", 200), ("/missing", "GET", 404)]
    if outage:
        cases.append(("/status", "GET", 502))
    else:
        cases.extend([("/status", "GET", 200), ("/status", "POST", 405)])
    for path, method, expected in cases:
        status, body = fetch(path, method)
        if status != expected:
            raise AssertionError(f"{method} {path}: expected {expected}, got {status}")
        if path == "/status" and status == 200 and json.loads(body) != {"status": "ok"}:
            raise AssertionError("Unexpected JSON payload")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--outage", action="store_true")
    args = parser.parse_args()
    deadline = time.monotonic() + 30
    while True:
        try:
            check(args.outage)
            print("PASS", "outage" if args.outage else "normal")
            break
        except (URLError, TimeoutError, AssertionError, ValueError):
            if time.monotonic() >= deadline:
                raise
            time.sleep(1)
