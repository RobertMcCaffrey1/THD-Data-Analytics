import pandas as pd
import urllib.parse

# Read the CSV
df = pd.read_csv("/Users/robertmccaffrey/THD Data Analytics/combined_calls_clean.csv")

# Keep only the Date column
df = df[["Date"]]

# Convert to datetime (very important)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Drop any rows where Date couldn't be parsed
df = df.dropna(subset=["Date"])

# Create a new column representing the start of the week (Monday)
df["WeekStart"] = df["Date"] - pd.to_timedelta(df["Date"].dt.weekday, unit='D')

# Group by WeekStart and count
weekly_counts = df.groupby("WeekStart").size().reset_index(name="CallCount")

# Rename columns for a cleaner CSV
weekly_counts = weekly_counts.rename(columns={
    "WeekStart": "Week",
    "CallCount": "Total Calls"
})

# Round or convert types if needed
weekly_counts["Total Calls"] = weekly_counts["Total Calls"].astype(int)

# Save to CSV
weekly_counts.to_csv("weekly_call_counts_clean.csv", index=False)

print("✅ Saved as weekly_call_counts_clean.csv")
print(weekly_counts)
file_link = "file://" + urllib.parse.quote("/Users/robertmccaffrey/THD Data Analytics/weekly_call_counts_clean.csv")

print(f"\n🔗 Open weekly summary in Finder or browser:\n{file_link}")