import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("filtered_brca_mutations.csv", low_memory=False)
print("Rows:", len(df))
print("Columns:", df.columns.tolist())

if "Variant_Classification" in df.columns:
  vc = df["Variant_Classification"].value_counts().head(10)
  plt.figure(figsize=(8, 4.5))
  vc.sort_values().plot(kind="barh")
  plt.title("Top 10 Variant Classifications (BRCA)")
  plt.xlabel("Count")
  plt.tight_layout()
  plt.savefig("variant_classification_top10.png", dpi=300)
  plt.close()

if "Hugo_Symbol" in df.columns:
  genes = df["Hugo_Symbol"].value_counts().head(10)
  plt.figure(figsize=(8, 4.5))
  genes.sort_values().plot(kind="barh")
  plt.title("Top 10 Mutated Genes (BRCA)")
  plt.xlabel("Count")
  plt.tight_layout()
  plt.savefig("top10_mutated_genes.png", dpi=300)
  plt.close()

print("Charts saved!")