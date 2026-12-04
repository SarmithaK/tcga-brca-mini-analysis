import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("filtered_brca_mutations.csv", low_memory=False)
print("Rows:", len(df))

if "Variant_Classification" in df.columns:
  vc = df["Variant_Classification"].value_counts()
  plt.figure(figsize=(8, 4.5))
  vc.sort_values().plot(kind="barh")
  plt.title("Variant Classifications in Filtered BRCA Dataset")
  plt.xlabel("Count")
  plt.tight_layout()
  plt.savefig("variant_classifications_brca.png", dpi=300)
  plt.close()

if "Hugo_Symbol" in df.columns:
  genes = df["Hugo_Symbol"].value_counts()
  plt.figure(figsize=(8, 4.5))
  genes.sort_values().plot(kind="barh")
  plt.title("Mutated Genes in Filtered BRCA Dataset")
  plt.xlabel("Count")
  plt.tight_layout()
  plt.savefig("mutated_genes_brca.png", dpi=300)
  plt.close()

print("Updated charts saved!")
