"""
=============================================================
  Data Cleaning & Visualization Project
  Script 2: data_visualization.py
  Purpose : Generate insightful charts from cleaned data
=============================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import os

# ── SETUP ─────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 120
os.makedirs("outputs", exist_ok=True)

print("=" * 55)
print("  Loading Cleaned Data for Visualization")
print("=" * 55)

df = pd.read_csv("outputs/cleaned_data.csv")
print(f"✅ Loaded: {df.shape[0]} rows × {df.shape[1]} columns\n")

# ── CHART 1: Salary Distribution by Department ───────────────
print("📊 Chart 1: Salary Distribution by Department")
fig, ax = plt.subplots(figsize=(10, 6))
dept_order = df.groupby("Department")["Salary"].median().sort_values().index
sns.boxplot(data=df, x="Department", y="Salary", order=dept_order,
            palette="Set2", ax=ax)
ax.set_title("Salary Distribution by Department", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Department", fontsize=12)
ax.set_ylabel("Salary (USD)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("outputs/chart1_salary_by_dept.png")
plt.close()
print("   ✅ Saved → outputs/chart1_salary_by_dept.png\n")

# ── CHART 2: Employee Count per Department (Bar) ─────────────
print("📊 Chart 2: Employee Count per Department")
fig, ax = plt.subplots(figsize=(9, 5))
dept_counts = df["Department"].value_counts()
colors = sns.color_palette("Set2", len(dept_counts))
bars = ax.bar(dept_counts.index, dept_counts.values, color=colors, edgecolor="white", linewidth=0.8)
for bar, val in zip(bars, dept_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
            str(val), ha="center", va="bottom", fontsize=11, fontweight="bold")
ax.set_title("Employee Count per Department", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Department", fontsize=12)
ax.set_ylabel("Number of Employees", fontsize=12)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("outputs/chart2_employee_count.png")
plt.close()
print("   ✅ Saved → outputs/chart2_employee_count.png\n")

# ── CHART 3: Gender Distribution (Pie) ───────────────────────
print("📊 Chart 3: Gender Distribution")
fig, ax = plt.subplots(figsize=(6, 6))
gender_counts = df["Gender"].value_counts()
ax.pie(gender_counts, labels=gender_counts.index, autopct="%1.1f%%",
       colors=["#66b3ff", "#ff9999"], startangle=140,
       wedgeprops=dict(edgecolor="white", linewidth=2))
ax.set_title("Gender Distribution", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/chart3_gender_pie.png")
plt.close()
print("   ✅ Saved → outputs/chart3_gender_pie.png\n")

# ── CHART 4: Age vs Salary Scatter ───────────────────────────
print("📊 Chart 4: Age vs Salary (Scatter)")
fig, ax = plt.subplots(figsize=(9, 6))
dept_list = df["Department"].unique()
palette = dict(zip(dept_list, sns.color_palette("tab10", len(dept_list))))
for dept, grp in df.groupby("Department"):
    ax.scatter(grp["Age"], grp["Salary"], label=dept,
               color=palette[dept], s=80, alpha=0.75, edgecolors="white", linewidth=0.5)
ax.set_title("Age vs Salary by Department", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Age", fontsize=12)
ax.set_ylabel("Salary (USD)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend(title="Department", bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=10)
plt.tight_layout()
plt.savefig("outputs/chart4_age_vs_salary.png", bbox_inches="tight")
plt.close()
print("   ✅ Saved → outputs/chart4_age_vs_salary.png\n")

# ── CHART 5: Avg Sales by Country ────────────────────────────
print("📊 Chart 5: Average Sales by Country")
fig, ax = plt.subplots(figsize=(9, 5))
avg_sales = df.groupby("Country")["Sales"].mean().sort_values(ascending=False)
colors = sns.color_palette("Blues_r", len(avg_sales))
bars = ax.bar(avg_sales.index, avg_sales.values, color=colors, edgecolor="white")
for bar, val in zip(bars, avg_sales.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 200,
            f"${val:,.0f}", ha="center", va="bottom", fontsize=10)
ax.set_title("Average Sales by Country", fontsize=15, fontweight="bold", pad=15)
ax.set_xlabel("Country", fontsize=12)
ax.set_ylabel("Average Sales (USD)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig("outputs/chart5_sales_by_country.png")
plt.close()
print("   ✅ Saved → outputs/chart5_sales_by_country.png\n")

# ── CHART 6: Correlation Heatmap ─────────────────────────────
print("📊 Chart 6: Correlation Heatmap")
fig, ax = plt.subplots(figsize=(8, 6))
numeric_cols = df.select_dtypes(include="number").drop(columns=["CustomerID"], errors="ignore")
corr = numeric_cols.corr()
mask = pd.DataFrame(False, index=corr.index, columns=corr.columns)
import numpy as np
mask.values[np.triu_indices_from(mask, k=1)] = True
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            linewidths=0.5, ax=ax, mask=mask, vmin=-1, vmax=1)
ax.set_title("Feature Correlation Heatmap", fontsize=15, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig("outputs/chart6_correlation_heatmap.png")
plt.close()
print("   ✅ Saved → outputs/chart6_correlation_heatmap.png\n")

print("=" * 55)
print("  ✅ All 6 Charts Generated Successfully!")
print("  📁 Check the 'outputs/' folder")
print("=" * 55)
