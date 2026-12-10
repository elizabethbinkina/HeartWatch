"""Compute Precision@5 and Precision@10 from completed human judgments."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "evaluation" / "relevance_judgments.csv"
if not path.exists():
    raise SystemExit("Missing relevance_judgments.csv. Complete relevance_judgments_to_complete.csv first.")
df = pd.read_csv(path)
required = {"Query", "Rank", "PMID", "Relevant"}
if required - set(df.columns):
    raise SystemExit(f"Missing columns: {sorted(required - set(df.columns))}")
df["Query"] = df["Query"].astype(str).str.strip()
df["Rank"] = pd.to_numeric(df["Rank"], errors="raise").astype(int)
df["Relevant"] = pd.to_numeric(df["Relevant"], errors="coerce")
if df["Query"].eq("").any() or not df["Relevant"].isin([0, 1]).all():
    raise SystemExit("Every row needs a query and a Relevant label of 0 or 1.")
if df.duplicated(["Query", "Rank"]).any():
    raise SystemExit("Duplicate Query/Rank rows found.")
rows, incomplete = [], []
for query, group in df.groupby("Query"):
    if set(group["Rank"]) != set(range(1, 11)):
        incomplete.append(query); continue
    group = group.sort_values("Rank")
    rows.append({"Query": query, "Precision@5": group.loc[group.Rank <= 5, "Relevant"].mean(),
                 "Precision@10": group.Relevant.mean()})
if not rows:
    raise SystemExit("No query has a complete set of ranks 1–10.")
metrics = pd.DataFrame(rows)
print(metrics.to_string(index=False))
print(f"Macro-average Precision@5: {metrics['Precision@5'].mean():.3f}")
print(f"Macro-average Precision@10: {metrics['Precision@10'].mean():.3f}")
if incomplete: print("Excluded incomplete queries:", ", ".join(incomplete))
metrics.to_csv(ROOT / "evaluation" / "precision_metrics.csv", index=False)
