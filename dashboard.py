#!/usr/bin/env python3
"""
Data Visualization Dashboard
----------------------------
Reads a CSV dataset and generates charts for analysis.

Features:
- Load CSV with pandas
- Generate bar chart, line chart, and heatmap
- Save plots as PNG files

Usage:
    python dashboard.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("sales.csv")
print("📂 Dataset loaded:")
print(df.head())

# 2. Sales over time (line chart)
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Date", y="Sales", hue="Product", marker="o")
plt.title("📈 Sales Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_over_time.png")
plt.close()
print("✅ Saved sales_over_time.png")

# 3. Revenue by product (bar chart)
plt.figure(figsize=(6, 5))
sns.barplot(data=df, x="Product", y="Revenue", estimator=sum)
plt.title("💰 Total Revenue by Product")
plt.tight_layout()
plt.savefig("revenue_by_product.png")
plt.close()
print("✅ Saved revenue_by_product.png")

# 4. Correlation heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(df[["Sales", "Revenue"]].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("🔥 Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.close()
print("✅ Saved correlation_heatmap.png")

print("🎉 Dashboard generation complete!")
