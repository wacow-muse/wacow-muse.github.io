#!/usr/bin/env python3
"""Check monitored websites and write status.json for GitHub Pages.

Only rewrites status.json when a site's up/down state changes, or when the
previous status is at least 50 minutes old (hourly heartbeat). This keeps
the repository from getting a commit every scheduled run.
"""

import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SITES = [
    {"name": "minpaku.ctrla.me", "url": "https://minpaku.ctrla.me/"},
    {"name": "www.aagd.com.tw", "url": "https://www.aagd.com.tw/"},
    {"name": "www.lihshinn.com", "url": "https://www.lihshinn.com/"},
    {"name": "www.hisir.com.tw", "url": "https://www.hisir.com.tw/about.php"},
    {"name": "shoushin.tw", "url": "https://shoushin.tw/"},
]

ROOT = Path(__file__).resolve().parent.parent
STATUS_PATH = ROOT / "status.json"
HEARTBEAT_SECONDS = 50 * 60


def check_once(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Muse-Website-Monitor/1.0 (+https://muse.ctrla.me/)",
            "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
        },
        method="GET",
    )
    started = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            # Read a small prefix so a hanging body does not stall the check.
            response.read(1024)
            status = response.status
        elapsed_ms = round((time.monotonic() - started) * 1000)
        protected = status in (401, 403, 429)
        return {
            # 401/403/429 means the site responded but blocked the monitor
            # request (common for GitHub Actions IPs); the site itself is up.
            "up": 200 <= status < 400 or protected,
            "http_status": status,
            "response_ms": elapsed_ms,
            "error": f"HTTP {status}（監測請求被網站防護擋下，網站本身有回應）" if protected else None,
        }
    except urllib.error.HTTPError as exc:
        elapsed_ms = round((time.monotonic() - started) * 1000)
        protected = exc.code in (401, 403, 429)
        return {
            "up": 200 <= exc.code < 400 or protected,
            "http_status": exc.code,
            "response_ms": elapsed_ms,
            "error": f"HTTP {exc.code}（監測請求被網站防護擋下，網站本身有回應）" if protected else f"HTTP {exc.code}",
        }
    except Exception as exc:  # DNS, TLS, timeout, connection errors, etc.
        elapsed_ms = round((time.monotonic() - started) * 1000)
        return {
            "up": False,
            "http_status": None,
            "response_ms": elapsed_ms,
            "error": f"{type(exc).__name__}: {exc}",
        }


def check_site(site):
    result = check_once(site["url"])
    if not result["up"]:
        # One confirmation retry reduces false alarms from transient blips.
        time.sleep(5)
        retry = check_once(site["url"])
        if retry["up"]:
            result = retry
        else:
            result = retry
    return {**site, **result}


def load_previous():
    try:
        return json.loads(STATUS_PATH.read_text(encoding="utf-8"))
    except Exception:
        return None


def main():
    now = datetime.now(timezone.utc)
    now_iso = now.isoformat().replace("+00:00", "Z")
    previous = load_previous()
    previous_by_url = {}
    if previous:
        previous_by_url = {s.get("url"): s for s in previous.get("sites", [])}

    sites = []
    for site in SITES:
        result = check_site(site)
        prev = previous_by_url.get(site["url"], {})
        if prev.get("up") == result["up"] and prev.get("since"):
            since = prev["since"]
        else:
            since = now_iso
        sites.append({**result, "checked_at": now_iso, "since": since})

    payload = {
        "generated_at": now_iso,
        "all_up": all(site["up"] for site in sites),
        "sites": sites,
    }

    should_write = True
    if previous:
        previous_states = [(s.get("url"), s.get("up")) for s in previous.get("sites", [])]
        current_states = [(s["url"], s["up"]) for s in sites]
        try:
            previous_time = datetime.fromisoformat(
                previous["generated_at"].replace("Z", "+00:00")
            )
            age_seconds = (now - previous_time).total_seconds()
        except Exception:
            age_seconds = HEARTBEAT_SECONDS + 1
        if previous_states == current_states and age_seconds < HEARTBEAT_SECONDS:
            should_write = False

    if should_write:
        STATUS_PATH.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"Wrote {STATUS_PATH} all_up={payload['all_up']}")
    else:
        print("Status unchanged and heartbeat not due; status.json left as-is.")

    for site in sites:
        state = "UP" if site["up"] else "DOWN"
        print(f"{state} {site['url']} status={site['http_status']} ms={site['response_ms']} error={site['error']}")


if __name__ == "__main__":
    main()
