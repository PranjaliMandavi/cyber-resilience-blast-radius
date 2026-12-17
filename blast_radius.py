import os
import pandas as pd
import networkx as nx
from pyvis.network import Network

os.makedirs("output", exist_ok=True)

# 1. Load data
vendors_df = pd.read_csv("data/business_vendors.csv")
subs_df = pd.read_csv("data/subprocessors.csv")

# 2. Build directed dependency graph: Business Function -> Vendor -> Sub-processor
G = nx.DiGraph()
COMPANY = "Acme Corp (Client)"
G.add_node(COMPANY, node_type="Company", color="#1f2937", size=35)

for _, row in vendors_df.iterrows():
    G.add_node(
        row["business_function"],
        node_type="Business Function",
        color="#2563eb",
        size=25,
    )
    G.add_node(
        row["vendor_name"],
        node_type="Tier-1 Vendor",
        color="#059669",
        size=22,
        criticality=row["criticality"],
        data_class=row["data_classification"],
    )
    G.add_edge(COMPANY, row["business_function"])
    G.add_edge(row["business_function"], row["vendor_name"])

for _, row in subs_df.iterrows():
    sub = row["subprocessor_name"]
    if sub not in G:
        G.add_node(
            sub,
            node_type=row["tier"],
            color="#d97706" if row["tier"] == "Tier-2" else "#7c3aed",
            size=20,
            service=row["service_type"],
            region=row["region"],
        )
    G.add_edge(row["vendor_name"], sub)

# 3. Calculate Concentration Risk & Blast Radius for every sub-processor
report_rows = []
sub_nodes = sorted(subs_df["subprocessor_name"].unique())

for sub in sub_nodes:
    # All upstream nodes that depend (directly or indirectly) on this sub-processor
    upstream = nx.ancestors(G, sub)
    hit_vendors = sorted([
        n for n in upstream if G.nodes[n].get("node_type") == "Tier-1 Vendor"
    ])
    hit_functions = sorted([
        n for n in upstream if G.nodes[n].get("node_type") == "Business Function"
    ])
    critical_hits = sum(
        1 for v in hit_vendors if G.nodes[v].get("criticality") == "Critical"
    )
    blast_pct = round((len(hit_vendors) / len(vendors_df)) * 100, 1)

    # Transparent rule-based risk rating (easy to defend in interviews)
    if blast_pct >= 60 or critical_hits >= 2:
        risk_rating = "Critical"
        G.nodes[sub]["color"] = "#dc2626"  # Highlight red on map
        G.nodes[sub]["size"] = 32
    elif len(hit_vendors) >= 2:
        risk_rating = "High"
    else:
        risk_rating = "Medium"

    report_rows.append({
        "Subprocessor": sub,
        "Direct_&_Indirect_Vendors_Hit": len(hit_vendors),
        "Blast_Radius_%_of_Vendors": blast_pct,
        "Critical_Vendors_Hit": critical_hits,
        "Affected_Vendors": ", ".join(hit_vendors),
        "Affected_Business_Functions": ", ".join(hit_functions),
        "Concentration_Risk": risk_rating,
        "Control_Mapping": "ISO 27001:2022 A.5.19-A.5.22, A.5.30 (ICT Continuity)",
    })

# 4. Export Risk Register CSV (sorted highest risk first)
report_df = pd.DataFrame(report_rows).sort_values(
    by=["Blast_Radius_%_of_Vendors", "Critical_Vendors_Hit"], ascending=False
)
report_df.to_csv("output/concentration_report.csv", index=False)

# 5. Export Interactive HTML Graph
net = Network(height="650px", width="100%", directed=True, bgcolor="#ffffff")
net.from_nx(G)

# Add hover tooltips
for node in net.nodes:
    nid = node["id"]
    attrs = G.nodes[nid]
    node["title"] = f"{nid} | Type: {attrs.get('node_type', 'N/A')}"

net.repulsion(node_distance=160, spring_length=150)
net.save_graph("output/blast_radius_map.html")

print("=== TOP CONCENTRATION RISKS ===")
print(report_df[["Subprocessor", "Direct_&_Indirect_Vendors_Hit", "Blast_Radius_%_of_Vendors", "Concentration_Risk"]].to_string(index=False))
print("\nSaved: output/blast_radius_map.html and output/concentration_report.csv")
