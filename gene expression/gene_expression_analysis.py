import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("gene_expression_data.csv")

# Calculate average expression for control and treated groups
df["Control_Avg"] = df[["Control_1", "Control_2"]].mean(axis=1)
df["Treated_Avg"] = df[["Treated_1", "Treated_2"]].mean(axis=1)

# Calculate fold change
df["Fold_Change"] = df["Treated_Avg"] / df["Control_Avg"]

# Calculate difference in expression
df["Expression_Difference"] = df["Treated_Avg"] - df["Control_Avg"]

# Sort genes by largest change
df_sorted = df.sort_values(by="Expression_Difference", ascending=False)

# Print summary
print("Top genes with increased expression:")
print(df_sorted[["Gene", "Control_Avg", "Treated_Avg", "Fold_Change", "Expression_Difference"]].head())

# Save processed results
df_sorted.to_csv("gene_expression_results.csv", index=False)

# Make a bar chart of expression difference
plt.figure(figsize=(10, 6))
plt.bar(df_sorted["Gene"], df_sorted["Expression_Difference"])
plt.xticks(rotation=45)
plt.ylabel("Treated Avg - Control Avg")
plt.xlabel("Gene")
plt.title("Gene Expression Changes After Treatment")
plt.tight_layout()
plt.savefig("gene_expression_barplot.png")
plt.show()