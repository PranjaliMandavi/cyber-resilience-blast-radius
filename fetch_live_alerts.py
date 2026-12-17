import json
import os
from datetime import datetime
import requests
import feedparser

os.makedirs("output", exist_ok=True)

CISA_KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
BLEEPING_RSS_URL = "https://www.bleepingcomputer.com/feed/"

# Keywords linking live alerts to nodes in supply_chain_roadmap.html
WATCHLIST = {
    "aws": ("a_aws", "AWS (ap-south-1)"),
    "amazon": ("a_aws", "AWS (ap-south-1)"),
    "salesforce": ("v_crm", "FinDesk CRM"),
    "oauth": ("a_oauth", "OAuth / SaaS Connectors"),
    "moveit": ("a_mft", "Managed File Transfer"),
    "progress": ("a_mft", "Managed File Transfer"),
    "crowdstrike": ("a_endpoint", "Endpoint Security Agent"),
    "microsoft": ("a_endpoint", "Endpoint Security Agent"),
    "windows": ("a_endpoint", "Endpoint Security Agent"),
}

def match_node(text):
    t = text.lower()
    for kw, (node_id, node_label) in WATCHLIST.items():
        if kw in t:
            return node_id, node_label
    return "", ""

alerts = []

# 1. CISA Known Exploited Vulnerabilities (JSON)
try:
    resp = requests.get(CISA_KEV_URL, timeout=20)
    resp.raise_for_status()
    vulns = sorted(
        resp.json().get("vulnerabilities", []),
        key=lambda x: x.get("dateAdded", ""),
        reverse=True,
    )
    for v in vulns[:25]:
        title = f"{v.get('vendorProject', '')} {v.get('product', '')} — {v.get('cveID', '')}"
        node_id, node_label = match_node(title)
        alerts.append({
            "source": "CISA KEV",
            "category": "Vulnerability",
            "date": v.get("dateAdded", ""),
            "title": v.get("vulnerabilityName", title),
            "summary": (
                f"{v.get('vendorProject')} {v.get('product')} ({v.get('cveID')}). "
                f"Ransomware use: {v.get('knownRansomwareCampaignUse', 'Unknown')}. "
                f"Due: {v.get('dueDate', 'N/A')}."
            ),
            "link": f"https://nvd.nist.gov/vuln/detail/{v.get('cveID', '')}",
            "severity": "Critical" if v.get("knownRansomwareCampaignUse") == "Known" else "High",
            "node_id": node_id,
            "node_label": node_label,
        })
except Exception as e:
    print(f"[WARN] CISA KEV fetch failed: {e}")

# 2. BleepingComputer (RSS)
try:
    feed = feedparser.parse(BLEEPING_RSS_URL)
    for entry in feed.entries[:20]:
        node_id, node_label = match_node(entry.title)
        alerts.append({
            "source": "BleepingComputer",
            "category": "Breach / News",
            "date": entry.get("published", "")[:16],
            "title": entry.title,
            "summary": "Recent cybersecurity incident / threat report.",
            "link": entry.link,
            "severity": "Watch" if not node_id else "High",
            "node_id": node_id,
            "node_label": node_label,
        })
except Exception as e:
    print(f"[WARN] BleepingComputer RSS fetch failed: {e}")

# Save as a JS file so local HTML loads cleanly without CORS errors
payload = {
    "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M IST"),
    "alerts": alerts,
}
with open("output/live_alerts_data.js", "w", encoding="utf-8") as f:
    f.write("window.LIVE_ALERTS_DATA = " + json.dumps(payload, indent=2) + ";\n")

matched = sum(1 for a in alerts if a["node_id"])
print(f"Saved {len(alerts)} live alerts ({matched} matched to your Blast Radius Map) -> output/live_alerts_data.js")
