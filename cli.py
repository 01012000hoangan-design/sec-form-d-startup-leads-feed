"""Zero-dependency AI/GEO & security.txt readiness CLI (calls public Edge auditor)."""
import json, sys, urllib.parse, urllib.request

API_BASE = "https://b2b-live-dom-auditor.autofactory-radar.workers.dev/v1/live/geo-ai?domain="

def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1].strip() in ("-h", "--help"):
        print("sec-form-d-startup-leads-feed CLI — AI/GEO (llms.txt, GPTBot, security.txt) readiness scanner")
        print("Usage: python cli.py [<domain>]  (default: cloudflare.com)")
        print(f"API Endpoint: {API_BASE}<domain>")
        print("Zero dependencies (Python 3.10+ stdlib). 0% PII.")
        return 0
    domain = (sys.argv[1] if len(sys.argv) > 1 else "cloudflare.com").strip()
    url = f"{API_BASE}{urllib.parse.quote(domain)}"
    req = urllib.request.Request(url, headers={"User-Agent": "sec-form-d-geo-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if data.get("ok") else 1

if __name__ == "__main__":
    raise SystemExit(main())
