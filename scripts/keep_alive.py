#!/usr/bin/env python3
"""Streamlit App Keep-Alive Worker.

Pings the deployed Streamlit application periodically to prevent Streamlit Community
Cloud hibernation/sleep, verify application health, and measure latency.

Usage:
    python scripts/keep_alive.py
    python scripts/keep_alive.py --url https://ai-inventory-optimization-buildsrivatsa.streamlit.app
    python scripts/keep_alive.py --retries 3 --timeout 20
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

DEFAULT_URL = os.environ.get(
    "STREAMLIT_APP_URL",
    "https://ai-inventory-optimization-buildsrivatsa.streamlit.app",
)
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36 (KeepAliveWorker/1.0)"
)


class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Custom handler to inspect 301/302/303 redirect responses directly."""

    def http_error_301(self, req, fp, code, msg, headers):
        return fp

    def http_error_302(self, req, fp, code, msg, headers):
        return fp

    def http_error_303(self, req, fp, code, msg, headers):
        return fp

    def http_error_307(self, req, fp, code, msg, headers):
        return fp


def make_request(url: str, timeout: int = 20, follow_redirects: bool = True, cookie: str = ""):
    """Send an HTTP GET request and return metadata."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
    }
    if cookie:
        headers["Cookie"] = cookie

    req = urllib.request.Request(url, headers=headers)
    opener = (
        urllib.request.build_opener()
        if follow_redirects
        else urllib.request.build_opener(NoRedirectHandler)
    )

    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as response:
            latency_ms = round((time.perf_counter() - t0) * 1000, 1)
            body_bytes = response.read(65536)  # Read up to 64KB
            body_text = body_bytes.decode("utf-8", errors="replace")
            status_code = getattr(response, "status", getattr(response, "code", 200))
            headers_dict = dict(response.headers)
            return {
                "ok": True,
                "status": status_code,
                "latency_ms": latency_ms,
                "headers": headers_dict,
                "body_snippet": body_text[:500],
                "error": None,
            }
    except urllib.error.HTTPError as e:
        latency_ms = round((time.perf_counter() - t0) * 1000, 1)
        body = e.read(1024).decode("utf-8", errors="replace") if hasattr(e, "read") else ""
        return {
            "ok": False,
            "status": e.code,
            "latency_ms": latency_ms,
            "headers": dict(e.headers),
            "body_snippet": body[:500],
            "error": f"HTTP {e.code}: {e.reason}",
        }
    except Exception as e:
        latency_ms = round((time.perf_counter() - t0) * 1000, 1)
        return {
            "ok": False,
            "status": 0,
            "latency_ms": latency_ms,
            "headers": {},
            "body_snippet": "",
            "error": str(e),
        }


def ping_app(base_url: str, retries: int = 3, timeout: int = 20, cookie: str = "") -> dict:
    """Execute health check and keep-alive sequence for the Streamlit app."""
    clean_url = base_url.rstrip("/")
    health_url = f"{clean_url}/_stcore/health"
    now_utc = datetime.now(timezone.utc).isoformat()

    print(f"[{now_utc}] Starting Streamlit keep-alive probe...")
    print(f"  Target: {clean_url}")
    print(f"  Health endpoint: {health_url}")

    results = {
        "timestamp": now_utc,
        "target_url": clean_url,
        "health_endpoint": health_url,
        "attempts": [],
        "overall_status": "UNKNOWN",
    }

    # Attempt probes
    for attempt in range(1, retries + 1):
        print(f"\n[Attempt {attempt}/{retries}] Pinging application root...")
        root_res = make_request(clean_url, timeout=timeout, follow_redirects=False, cookie=cookie)

        print(f"  Root status: {root_res['status']} ({root_res['latency_ms']} ms)")
        if root_res["error"]:
            print(f"  Root warning: {root_res['error']}")

        # Streamlit health check probe
        print(f"[Attempt {attempt}/{retries}] Pinging _stcore/health...")
        health_res = make_request(health_url, timeout=timeout, follow_redirects=False, cookie=cookie)
        print(f"  Health status: {health_res['status']} ({health_res['latency_ms']} ms)")

        attempt_info = {
            "attempt": attempt,
            "root": root_res,
            "health": health_res,
        }
        results["attempts"].append(attempt_info)

        # Interpret status:
        # 1. 200 OK -> Fully awake and serving
        if health_res["status"] == 200 or root_res["status"] == 200:
            results["overall_status"] = "HEALTHY_ACTIVE"
            print("  Status: App is ACTIVE and responding with 200 OK.")
            break

        # 2. 303 See Other -> Redirect to Streamlit auth gateway
        # This confirms Streamlit Cloud DNS, edge proxy, and container router are active.
        if root_res["status"] in (301, 302, 303, 307):
            loc = root_res["headers"].get("Location", root_res["headers"].get("location", ""))
            if "share.streamlit.io" in loc:
                results["overall_status"] = "ACTIVE_AUTH_GATEWAY"
                results["auth_redirect"] = loc
                print(f"  Status: Streamlit Cloud gateway responding (303 Auth Redirect).")
                print("  Container routing touched and kept warm.")
                break

        # 3. Check for sleep/wake screen
        if "sleep" in root_res["body_snippet"].lower() or "wake" in root_res["body_snippet"].lower():
            print("  Notice: Sleeping app screen detected. Triggering warm-up request...")
            # Trigger full follow-redirect request to provoke wake-up
            wake_res = make_request(clean_url, timeout=timeout + 10, follow_redirects=True, cookie=cookie)
            results["overall_status"] = "WAKING_UP"
            print(f"  Wakeup request sent (status {wake_res['status']}).")
            time.sleep(3)
            continue

        if attempt < retries:
            print("  Waiting 2 seconds before retry...")
            time.sleep(2)

    if results["overall_status"] == "UNKNOWN":
        results["overall_status"] = "UNREACHABLE_OR_FAILED"

    print("\n--------------------------------------------------")
    print(f"Keep-Alive Summary: {results['overall_status']}")
    print("--------------------------------------------------")
    return results


def main():
    parser = argparse.ArgumentParser(description="Streamlit Keep-Alive Worker")
    parser.add_argument("--url", default=DEFAULT_URL, help="Base URL of Streamlit application")
    parser.add_argument("--retries", type=int, default=3, help="Number of retry attempts")
    parser.add_argument("--timeout", type=int, default=20, help="Request timeout in seconds")
    parser.add_argument("--cookie", default=os.environ.get("STREAMLIT_COOKIE", ""), help="Optional auth cookie")
    parser.add_argument("--json", action="store_true", help="Output JSON results")
    args = parser.parse_args()

    results = ping_app(base_url=args.url, retries=args.retries, timeout=args.timeout, cookie=args.cookie)

    if args.json:
        print(json.dumps(results, indent=2))

    # Exit code: 0 for healthy or active auth gateway; 1 for unreachable
    if results["overall_status"] in ("HEALTHY_ACTIVE", "ACTIVE_AUTH_GATEWAY", "WAKING_UP"):
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
