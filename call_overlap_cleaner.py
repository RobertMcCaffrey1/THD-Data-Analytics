import pandas as pd
import glob
import os

# 🔹 1. Folder where your call exports are saved (READ-ONLY)
source_path = "/Users/robertmccaffrey/Library/CloudStorage/OneDrive-SharedLibraries-csulb/ITS-THD - Data Analytics/Call Data/Call Queue Reports"

# 🔹 2. Folder where cleaned files will be saved (LOCAL WRITE)
output_path = "/Users/robertmccaffrey/THD Data Analytics/"

# Ensure output folder exists
os.makedirs(output_path, exist_ok=True)

# 🔹 3. Read all CSV files in the source folder
all_files = glob.glob(source_path + "/*.csv")
print(f"Found {len(all_files)} files to combine...")

if len(all_files) == 0:
    print("⚠️ No CSV files found in the source folder. Check your path.")
    exit()

# Combine all CSVs (read-only)
df = pd.concat((pd.read_csv(f) for f in all_files), ignore_index=True)
print(f"Total rows before cleaning: {len(df)}")

# 🔹 4. Clean up the Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date"])

# 🔹 5. Remove overlaps or duplicates
if "DocumentID" in df.columns:
    df = df.drop_duplicates(subset=["DocumentID"])
    print("✅ Removed duplicate DocumentIDs.")
else:
    df = df.drop_duplicates(subset=["Date"], keep="last")
    print("⚠️ No DocumentID column found. Removed duplicates by Date instead.")

# 🔹 6. Create WeekStart and count weekly calls
df["WeekStart"] = df["Date"] - pd.to_timedelta(df["Date"].dt.weekday, unit="D")
weekly_counts = df.groupby("WeekStart").size().reset_index(name="Total Calls")

# 🔹 7. Save outputs ONLY to your local folder (not OneDrive)
combined_path = os.path.join(output_path, "combined_calls_clean.csv")
weekly_path = os.path.join(output_path, "weekly_call_counts_clean.csv")

df.to_csv(combined_path, index=False)
weekly_counts.to_csv(weekly_path, index=False)

print("\n✅ Saved new cleaned files locally:")
print(f"   • {combined_path}")
print(f"   • {weekly_path}")
print("\n🛡️ Your OneDrive files were read but not modified.")