import pandas as pd
import os

# 1️⃣ File path (just your test file)
ticket_file = "/Users/robertmccaffrey/Downloads/Fall 2025 - Current-10-01-2025.xlsx"

# 2️⃣ Output folder for Power BI-ready CSV
output_path = "/Users/robertmccaffrey/THD Data Analytics/"
os.makedirs(output_path, exist_ok=True)

# 3️⃣ Read Excel file
df = pd.read_excel(ticket_file)
print(f"Loaded file with {len(df)} rows")

# 4️⃣ Clean up and standardize column names
df.columns = df.columns.str.strip()

# 5️⃣ Keep only what you need
keep_cols = ["Source", "Type", "Created"]
df = df[[col for col in keep_cols if col in df.columns]]

# 6️⃣ Convert 'Created' to proper datetime
df["Created"] = pd.to_datetime(df["Created"], errors="coerce")
df = df.dropna(subset=["Created"])

# 7️⃣ Add week and year
df["WeekStart"] = df["Created"] - pd.to_timedelta(df["Created"].dt.weekday, unit="D")
df["Year"] = df["Created"].dt.year

# 8️⃣ Group by week, source, and type
weekly_counts = (
    df.groupby(["Year", "WeekStart", "Source", "Type"])
      .size()
      .reset_index(name="Amount")
      .sort_values(["Year", "WeekStart", "Amount"], ascending=[True, True, False])
)

# 9️⃣ Save Power BI–ready CSV
output_file = os.path.join(output_path, "tickets_weekly_clean.csv")
weekly_counts.to_csv(output_file, index=False)

print(f"\n✅ Power BI–ready dataset saved to:\n   {output_file}")
print("\nSample of cleaned data:")
print(weekly_counts.head(10))