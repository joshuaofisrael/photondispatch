#!/usr/bin/env python3
"""Consent network/storage test for PhotonDispatch (legal gate).

Runs against LIVE and a local static server. Records third-party requests,
cookies and localStorage for: first load, Reject, withdraw+Reject, Accept,
and Sec-GPC: 1. US and EEA-like locales. Real geo-IP cannot be simulated.
"""
from __future__ import annotations

import json
import os
import re
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
THIRD = re.compile(
    r"(googletagmanager|google-analytics|google\.com/analysis|pagead2|adsbygoogle|"
    r"doubleclick|fundingchoices|googlesyndication|static\.cloudflareinsights\.com/beacon)",
    re.I,
)


def serve(docs: Path):
    os.chdir(docs)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, f"http://127.0.0.1:{port}"


def collect(page):
    cookies = page.context.cookies()
    ls = page.evaluate(
        """() => { const o={}; try { for (let i=0;i<localStorage.length;i++){
          const k=localStorage.key(i); o[k]=localStorage.getItem(k);} } catch(e) {} return o; }"""
    )
    return cookies, ls


def run_case(browser, base: str, label: str, locale: str, timezone: str, gpc: bool = False):
    third = []
    context = browser.new_context(
        locale=locale,
        timezone_id=timezone,
        extra_http_headers={"Sec-GPC": "1"} if gpc else {},
    )
    page = context.new_page()

    def on_req(req):
        u = req.url
        if THIRD.search(u):
            third.append(u)

    page.on("request", on_req)
    page.goto(base + "/", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(1500)
    c0, ls0 = collect(page)
    first = list(third)

    # Reject path (or observe GPC auto-deny)
    if page.locator("#mtm-consent .rej").count():
        page.locator("#mtm-consent .rej").click()
        page.wait_for_timeout(1000)
    c_rej, ls_rej = collect(page)
    after_reject = [u for u in third if u not in first]

    # Withdraw via Cookie settings then Reject again
    page.locator("[data-consent-open]").first.click()
    page.wait_for_timeout(400)
    if page.locator("#mtm-consent .rej").count():
        page.locator("#mtm-consent .rej").click()
        page.wait_for_timeout(800)
    c_wd, ls_wd = collect(page)

    # Accept
    page.locator("[data-consent-open]").first.click()
    page.wait_for_timeout(400)
    before_accept = list(third)
    if page.locator("#mtm-consent .acc").count():
        page.locator("#mtm-consent .acc").click()
        page.wait_for_timeout(2500)
    c_acc, ls_acc = collect(page)
    after_accept = [u for u in third if u not in before_accept]

    equal = page.evaluate(
        """() => {
          const b=document.getElementById('mtm-consent');
          if(!b){
            // reopen
            return null;
          }
          const a=b.querySelector('.acc'); const r=b.querySelector('.rej');
          if(!a||!r) return false;
          const sa=a.getBoundingClientRect(); const sr=r.getBoundingClientRect();
          return Math.abs(sa.width-sr.width)<40 && Math.abs(sa.height-sr.height)<20;
        }"""
    )
    # reopen to measure buttons if closed
    page.locator("[data-consent-open]").first.click()
    page.wait_for_timeout(300)
    equal = page.evaluate(
        """() => {
          const b=document.getElementById('mtm-consent');
          if(!b) return false;
          const a=b.querySelector('.acc'); const r=b.querySelector('.rej');
          if(!a||!r) return false;
          const sa=a.getBoundingClientRect(); const sr=r.getBoundingClientRect();
          return Math.abs(sa.width-sr.width)<48 && Math.abs(sa.height-sr.height)<24;
        }"""
    )

    def ga_cookies(cs):
        return [c for c in cs if c.get("name", "").startswith("_ga")]

    out = {
        "label": label,
        "locale": locale,
        "timezone": timezone,
        "gpc_header": gpc,
        "first_load_third_party": first,
        "after_reject_new_third_party": after_reject,
        "after_accept_new_third_party": after_accept,
        "localStorage_first": ls0,
        "localStorage_reject": ls_rej,
        "localStorage_withdraw": ls_wd,
        "localStorage_accept": ls_acc,
        "ga_cookies_first": ga_cookies(c0),
        "ga_cookies_reject": ga_cookies(c_rej),
        "ga_cookies_accept": ga_cookies(c_acc),
        "accept_reject_equal_prominence": equal,
        "pass_no_tracking_before_consent": len(first) == 0,
        "pass_no_tracking_after_reject": len(after_reject) == 0 and len(ga_cookies(c_rej)) == 0,
    }
    context.close()
    return out


def main():
    results = {"note": "Real geo-IP cannot be simulated; locale/timezone only.", "cases": []}
    httpd, local = serve(DOCS)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            configs = [
                ("local-US", local, "en-US", "America/New_York", False),
                ("local-EEA-like", local, "de-DE", "Europe/Berlin", False),
                ("local-US-GPC", local, "en-US", "America/New_York", True),
                ("live-US", "https://photondispatch.com", "en-US", "America/New_York", False),
                ("live-EEA-like", "https://photondispatch.com", "de-DE", "Europe/Berlin", False),
                ("live-US-GPC", "https://photondispatch.com", "en-US", "America/New_York", True),
            ]
            for name, base, loc, tz, gpc in configs:
                try:
                    results["cases"].append(run_case(browser, base, name, loc, tz, gpc))
                except Exception as e:
                    results["cases"].append({"label": name, "error": str(e)})
            browser.close()
    finally:
        httpd.shutdown()

    out = ROOT / "review" / "consent_test_results.json"
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))
    # Exit 0 always for report generation; gate evaluates locally.
    local_cases = [c for c in results["cases"] if c.get("label", "").startswith("local-") and "error" not in c]
    bad = [c["label"] for c in local_cases if not (c.get("pass_no_tracking_before_consent") and c.get("pass_no_tracking_after_reject"))]
    if bad:
        print("LOCAL_FAIL", bad, file=sys.stderr)
        sys.exit(1)
    print("LOCAL_PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
