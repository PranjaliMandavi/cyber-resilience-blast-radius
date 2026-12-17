# Cyber Resilience & Blast Radius Platform

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Zero AI](https://img.shields.io/badge/Logic-Zero--AI%20%7C%20Deterministic-success)
![Standards](https://img.shields.io/badge/Mapped%20To-ISO%2027001%20%7C%20MITRE%20ATT%26CK%20%7C%20Kill%20Chain-6d28d9)
![Threat Intel](https://img.shields.io/badge/Feeds-CISA%20KEV%20%7C%20BleepingComputer-dc2626)
![Deployment](https://img.shields.io/badge/Run-Zero%20Server%20%7C%20Single%20HTML-0f172a)

An **end-to-end, zero-AI, rule-based Cyber Resilience Dashboard** that unifies **third- and fourth-party supply-chain risk**, **live threat intelligence**, and **interactive internal network attack simulation** in a single browser-based platform.

Built to answer three questions enterprise risk teams ask every day:
1. **External Risk:** *If a shared cloud/Tier-3 sub-processor fails, which vendors and business functions collapse?*
2. **Active Threats:** *Are any real-world exploited vulnerabilities hitting our mapped supply chain right now?*
3. **Internal Resilience:** *If one device is compromised, how does the attack spread across our network—and which exact control stops it?*

---

## Visual Walkthrough

### 1. Supply-Chain Blast Radius Map *(TPRM & Concentration Risk)*
![Supply-Chain Blast Radius Map] <img width="2242" height="1216" alt="image" src="https://github.com/user-attachments/assets/ebcb05e5-11c9-4702-bcaf-fa223d96f6d9" />
<img width="1812" height="981" alt="image" src="https://github.com/user-attachments/assets/7b156c4e-1512-4204-91e3-cc1dbc8e7d95" />



*Traces cascading domino impact from **Real-World Breaches → Shared Tier-2/3 Assets → Tier-1 Vendors → Business Functions**. Click **Simulate AWS Outage** to expose a hidden Tier-3 single point of failure (100% vendor blast radius).*

### 2. Live Threat Feed *(Cyber Threat Intelligence)*
![Live Threat Feed]<img width="1069" height="1386" alt="image" src="https://github.com/user-attachments/assets/80a4a22e-36ef-47b1-8191-29cd48fd356d" />

*Fetches live **CISA KEV (JSON)** and **BleepingComputer (RSS)** alerts via Python, highlights entries matching mapped vendor nodes, and provides one-click jumping straight back to the interactive blast radius map.*

### 3. Org Attack Simulator *(MITRE ATT&CK, Kill Chain & Custom Topology)*
![Org Attack Simulator] <img width="1719" height="1395" alt="image" src="https://github.com/user-attachments/assets/108e0503-0ea2-4d11-81e5-a7c36ade586c" />

*Wave-by-wave animated propagation across a **Core → Distribution → Access** network (with three separate broadcast domains), a **Start Blank** custom architecture builder, toggleable defensive controls, **MITRE ATT&CK** badges, a **7-phase Cyber Kill Chain** bar, and **1-click Risk Register CSV export**.*

---

## System Architecture

```text
[ External Feeds ]                          [ Static / Custom Data ]
 CISA KEV (JSON)                             data/business_vendors.csv
 BleepingComputer (RSS)                      data/subprocessors.csv
         │                                            │
         ▼                                            ▼
 fetch_live_alerts.py                        Core–Dist–Access Preset
 (watchlist matching)                        + Custom Device Builder
         │                                            │
         ▼                                            ▼
 output/live_alerts_data.js ────────► output/supply_chain_roadmap.html
 (CORS-free local JS data)             ├── Tab 1: Supply-Chain Blast Radius
                                       ├── Tab 2: Live Threat Feed
                                       └── Tab 3: Org Attack Simulator
                                                     │
                                                     ▼
                                           Risk Register CSV Export
```

---

## Key Capabilities & Enterprise Alignment

| Capability | What It Does | Consulting / GRC Value |
| :--- | :--- | :--- |
| **Nth-Party Concentration Risk** | Maps Tier-1 vendors alongside hidden Tier-2/3 sub-processors and quantifies **Blast Radius %**. | Exposes correlated outage risk missed by direct vendor checklists (**TPRM**). |
| **Threat-Informed Risk Tracking** | Ingests **CISA KEV** + **BleepingComputer RSS** and links matching alerts directly to graph nodes. | Bridges raw **Cyber Threat Intelligence** into actionable asset-level risk visibility. |
| **Animated Attack Propagation** | Simulates hop-by-hop spread across **5 attack categories** with directional arrowheads and a live wave ticker. | Visualizes lateral/vertical movement and makes technical risk readable for non-technical stakeholders. |
| **Control Effectiveness Testing** | Interactive toggles for **VLAN Segmentation, MFA, WAF/Rate Limit, EDR/Backups, PAM, and Patching/SHA-256+**. | Demonstrates *Inherent vs. Residual* impact in real time (**Cyber Transformation**). |
| **Custom Architecture Builder** | Supports **Clear Canvas (Start Blank)**, adding/deleting custom devices (`Router`, `Gateway`, `Firewall`, `Switch`, `Server`, `DB`, `Endpoint`, `Vendor VPN`), and custom links. | Reusable learning & tabletop-exercise sandbox for any client topology. |
| **Risk Register Export** | Exports impacted assets, criticality, MITRE ID, Blast %, mitigation, patching steps, and track tag to **CSV**. | Mirrors structured remediation registers used in **ServiceNow IRM, Archer, Workiva, and MetricStream**. |

---

## Attack Categories, Frameworks & Controls Mapped

| Category | Simulated Attacks | MITRE ATT&CK | Kill Chain Focus | Key Control / Patch |
| :--- | :--- | :--- | :--- | :--- |
| **Social Engineering** | Phishing, Spear-Phishing, Whaling | `T1566`, `T1566.002` | Delivery → Exploitation | Phishing-resistant MFA, DMARC/DKIM, email gateway rules |
| **Network & Traffic** | DoS/DDoS, MITM, Eavesdropping, DNS Spoofing, Session Hijacking | `T1498`, `T1557`, `T1185` | C2 / Actions on Objectives | WAF/rate limiting, VLAN segmentation, DAI, TLS 1.3, DNSSEC |
| **Web & App** | SQL Injection, XSS, Drive-By Attacks | `T1190`, `T1189` | Delivery → Exploitation | Parameterized queries, CSP, WAF, browser/framework patching |
| **Auth & Access** | Brute Force, Password Attacks, Insider Threats | `T1110`, `T1078` | Exploitation / Skips perimeter | MFA, lockout policies, RBAC, PAM (vaulting + JIT), DLP |
| **Malware & Crypto** | Ransomware, Trojan Horses, Birthday Attacks | `T1486`, `T1566` *(N/A for crypto)* | Installation → Actions on Objectives | VLAN isolation, EDR, offline backups, retire MD5/SHA-1 → SHA-256+ |

---

## Real-World Supply-Chain Incidents Referenced
* **Salesloft Drift Attack (Aug 2025):** Compromised OAuth/refresh tokens impacted **700+ organizations**, bypassing MFA to pull data and secrets from connected SaaS platforms.
* **CrowdStrike Outage (Jul 2024):** Defective Channel File 291 update crashed **~8.5 million Windows devices**, cancelling **5,078 flights** and disrupting banking, retail, and healthcare.
* **MOVEit Transfer Breach (May 2023):** Zero-day exploitation in a shared managed file-transfer tool impacted **2,559 organizations and 66M+ individuals**.

## Standards & Regulatory Frameworks
* **ISO/IEC 27001:2022:** `A.5.15` (Access Control), `A.5.17` (Auth Info), `A.5.19–A.5.22` (Supplier Relationships), `A.5.30` (ICT Continuity), `A.8.8` (Vulnerability Mgmt), `A.8.32` (Change Mgmt)
* **DPDP Act 2023:** Data-fiduciary awareness on PII, payroll, and KYC vendor flows
* **MITRE ATT&CK** & **Lockheed Martin 7-Phase Cyber Kill Chain**

---

## Repository Structure

```text
├── data/
│   ├── business_vendors.csv       # Tier-1 vendor & business function mappings
│   └── subprocessors.csv          # Tier-2/3 sub-processor dependencies
├── output/
│   ├── supply_chain_roadmap.html  # Unified 3-tab interactive dashboard
│   └── live_alerts_data.js        # Generated CISA KEV + BleepingComputer snapshot
├── screenshots/
│   ├── blast_radius_map.png
│   ├── live_threat_feed.png
│   └── org_attack_simulator.png
├── fetch_live_alerts.py           # Threat feed fetcher & node matcher
├── requirements.txt               # Python dependencies (requests, feedparser)
└── README.md
```

---

## Quick Start (Run Locally)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Fetch fresh threat intelligence (generates output/live_alerts_data.js)
python fetch_live_alerts.py

# 3. Open the platform in any browser (no local server needed)
# Double-click output/supply_chain_roadmap.html
```

---

## Design Choice: Why Zero-AI?
GRC audits, vendor risk assessments, and executive control reviews require **transparent, repeatable, and defensible logic**—not black-box predictions. Every Blast %, propagation path, and Kill Chain break point in this tool traces directly to an explicit graph rule and toggleable control.

---

## Roadmap / Future Scope
* **CERT-In Advisories** integration for India-specific vulnerability notes
* **Ransomware.live** API integration for leak-site monitoring
* Automated evidence-expiry tracking for vendor **ISO 27001 / SOC 2 Type II** reports
* **GitHub Actions** scheduled daily refresh for `output/live_alerts_data.js`

---

## Disclaimer
Vendor names, internal network topologies, and dependency mappings in this dashboard are **illustrative mock datasets** created for educational and portfolio demonstration purposes. Real-world breach figures and live threat feeds reflect publicly available sources.
