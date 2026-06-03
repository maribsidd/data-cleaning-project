"""
=============================================================
  Data Cleaning & Visualization Project
  Script 1: data_cleaning.py
  Purpose : Load raw data, clean it, and save cleaned output
=============================================================
"""

import pandas as pd
import numpy as np
import os

# ── 1. LOAD DATA ─────────────────────────────────────────────
print("=" * 55)
print("  STEP 1: Loading Raw Data")
print("=" * 55)

df = pd.read_csv("data/raw_data.csv")
print(f"✅ Loaded dataset: {df.shape[0]} rows × {df.shape[1]} columns\n")
print(df.head())

# ── 2. INITIAL INSPECTION ─────────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 2: Initial Inspection")
print("=" * 55)

print("\n📋 Data Types:")
print(df.dtypes)

print("\n❓ Missing Values:")
print(df.isnull().sum())

print("\n📊 Basic Statistics:")
print(df.describe())

# ── 3. HANDLE DUPLICATES ──────────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 3: Removing Duplicates")
print("=" * 55)

before = len(df)
df.drop_duplicates(inplace=True)
after = len(df)
print(f"🗑️  Removed {before - after} duplicate row(s). Rows remaining: {after}")

# ── 4. HANDLE MISSING VALUES ──────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 4: Handling Missing Values")
print("=" * 55)

# Fill missing Age with median
median_age = df["Age"].median()
df["Age"].fillna(median_age, inplace=True)
print(f"✅ Filled missing 'Age' with median: {median_age}")

# Fill missing Salary with mean per Department
df["Salary"] = df.groupby("Department")["Salary"].transform(
    lambda x: x.fillna(x.mean())
)
print("✅ Filled missing 'Salary' with department-wise mean")

# Fill missing Gender with mode
mode_gender = df["Gender"].mode()[0]
df["Gender"].fillna(mode_gender, inplace=True)
print(f"✅ Filled missing 'Gender' with mode: {mode_gender}")

print(f"\n✅ Missing values after cleaning:\n{df.isnull().sum()}")

# ── 5. HANDLE OUTLIERS ────────────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 5: Handling Outliers")
print("=" * 55)

# Age outlier: realistic range 18-65
outliers_age = df[(df["Age"] < 18) | (df["Age"] > 65)]
print(f"⚠️  Age outliers found: {len(outliers_age)} row(s)")
print(outliers_age[["Name", "Age"]])

df = df[(df["Age"] >= 18) & (df["Age"] <= 65)]
print(f"✅ Outlier rows removed. Rows remaining: {len(df)}")

# ── 6. DATA TYPE FIXES ────────────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 6: Fixing Data Types")
print("=" * 55)

df["Age"] = df["Age"].astype(int)
df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])
df["YearsAtCompany"] = (pd.Timestamp("today") - df["JoiningDate"]).dt.days // 365
print("✅ Converted 'Age' to int")
print("✅ Parsed 'JoiningDate' as datetime")
print("✅ Created new column: 'YearsAtCompany'")

# ── 7. SAVE CLEANED DATA ──────────────────────────────────────
print("\n" + "=" * 55)
print("  STEP 7: Saving Cleaned Data")
print("=" * 55)

os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/cleaned_data.csv", index=False)
print(f"💾 Saved cleaned data → outputs/cleaned_data.csv")
print(f"   Final shape: {df.shape[0]} rows × {df.shape[1]} columns")
print("\n✅ Data Cleaning Complete!\n")
