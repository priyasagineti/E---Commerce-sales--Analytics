
import pandas as pd
import numpy as np


file_path ="C:\\Users\\Priya\\Downloads\\EXCEL project 1.xlsx"
sheet1 = pd.read_excel(file_path, sheet_name=0)
sheet2 = pd.read_excel(file_path, sheet_name=1)

# Combine both sheets
df = pd.concat([sheet1, sheet2], ignore_index=True)

print("Original Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

df.columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]
print("\nRenamed Columns:")
print(df.columns)

text_columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Country"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()
    df[col] = df[col].replace("", pd.NA)


df["InvoiceNo"] = df["InvoiceNo"].astype("string")
df["StockCode"] = df["StockCode"].astype("string")

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)


customer_numeric = pd.to_numeric(
    df["CustomerID"],
    errors="coerce"
)

df["CustomerID"] = (
    customer_numeric.astype("Int64").astype("string")
)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values Before Duplicate Removal:")
print(df.isnull().sum())


duplicate_count = df.duplicated().sum()

print("\nDuplicate Rows:", duplicate_count)

df = df.drop_duplicates().copy()

print("Shape After Removing Duplicates:", df.shape)



df["IsCancelled"] = (
    df["InvoiceNo"]
    .str.upper()
    .str.startswith("C", na=False)
)

print("\nCancelled Invoice Count:")
print(df["IsCancelled"].sum())


print("\nNegative Quantity Records:")
print(df[df["Quantity"] < 0].head())

print("\nZero or Negative Price Records:")
print(df[df["UnitPrice"] <= 0].head())


conditions = [
    df["IsCancelled"],
    df["Quantity"].lt(0),
    df["Quantity"].gt(0) & df["UnitPrice"].gt(0),
    df["Quantity"].eq(0),
    df["UnitPrice"].le(0)
]

labels = [
    "Cancelled Invoice",
    "Return / Negative Quantity",
    "Positive Sale",
    "Zero Quantity",
    "Zero or Negative Price"
]

df["TransactionType"] = np.select(
    conditions,
    labels,
    default="Other / Incomplete"
)

print("\nTransaction Type Counts:")
print(df["TransactionType"].value_counts())

# Revenue Calculation

df["Revenue"] = (
    df["Quantity"] * df["UnitPrice"]
)

print("\nRevenue Column:")
print(df[["Quantity", "UnitPrice", "Revenue"]].head())


df["Year"] = df["InvoiceDate"].dt.year

df["Month"] = df["InvoiceDate"].dt.month

df["MonthName"] = (
    df["InvoiceDate"].dt.month_name()
)

df["YearMonth"] = (
    df["InvoiceDate"]
    .dt.to_period("M")
    .astype("string")
)


sales_df = df[
    (~df["IsCancelled"]) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (df["InvoiceDate"].notna())
].copy()

print("\nValid Sales Dataset Shape:")
print(sales_df.shape)

print("\nValid Sales Dataset:")
print(sales_df.head())


print("\nAll Transactions Shape:")
print(df.shape)

print("\nAll Transactions Missing Values:")
print(df.isnull().sum())

print("\nValid Sales Missing Values:")
print(sales_df.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# ==========================================
# 14. EXPORT CLEANED DATASETS
# ==========================================

df.to_csv(
    "cleaned_all_transactions.csv",
    index=False,
    encoding="utf-8-sig"
)

sales_df.to_csv(
    "cleaned_valid_sales.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================
# 15. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print("Original Rows:", len(sheet1) + len(sheet2))
print("Duplicates Removed:", duplicate_count)
print("All Transactions Rows:", len(df))
print("Valid Sales Rows:", len(sales_df))

print("\nData Cleaning Completed Successfully!")
