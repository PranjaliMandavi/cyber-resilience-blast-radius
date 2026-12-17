# Supply-Chain Blast Radius Map & Live Threat Feed

A **zero-AI, deterministic, rule-based** interactive dashboard built to model **third- and fourth-party vendor concentration risk**, connect **real-world supply-chain breaches** to business impact, and overlay **live threat intelligence**—all in a single browser-based interface.

Designed for **Third-Party Risk Management (TPRM)**, **GRC / Operational Resilience**, and **preventive cybersecurity** use cases.

---

## Screenshots

### 1. Interactive Supply-Chain Blast Radius Map
![Supply-Chain Blast Radius Map](screenshots/blast_radius_map.png)
*Click any node (breach, shared Tier-2/3 asset, Tier-1 vendor, or business function) to highlight upstream triggers and downstream cascading impact, complete with Blast % metrics and ISO/IEC 27001:2022 control mappings.*

### 2. Live Threat Feed
![Live Threat Feed](screenshots/live_threat_feed.png)
*Fetches live vulnerability and breach reports from **CISA KEV (JSON)** and **BleepingComputer (RSS)**, flags alerts matching mapped supply-chain nodes, and links straight back to the interactive map.*

---

## Project Structure

```text
├── data/
│   ├── business_vendors.csv      # Tier-1 vendor & business function mappings
│   └── subprocessors.csv         # Tier-2/3 sub-processor dependencies
├── output/
│   ├── supply_chain_roadmap.html # Standalone interactive 2-tab dashboard
│   └── live_alerts_data.js       # Generated threat feed snapshot (avoids CORS issues)
├── screenshots/
│   ├── blast_radius_map.png
│   └── live_threat_feed.png
├── fetch_live_alerts.py          # Python script to pull CISA KEV + BleepingComputer alerts
├── requirements.txt              # Python dependencies (requests, feedparser)
└── README.md
