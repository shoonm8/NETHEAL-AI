
import pandas as pd

# Load network dataset
df = pd.read_csv("data/network_data.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Calculate time difference
time_diff = df["timestamp"].diff().dt.total_seconds()

# Calculate network traffic rates (bytes per second)
df["received_rate"] = (
    df["bytes_received"].diff() / time_diff
)

df["sent_rate"] = (
    df["bytes_sent"].diff() / time_diff
)

# Calculate packet rates
df["received_packets_rate"] = (
    df["packets_received"].diff() / time_diff
)

df["sent_packets_rate"] = (
    df["packets_sent"].diff() / time_diff
)

# Handle missing and invalid values
df = df.replace([float("inf"), float("-inf")], 0)
df = df.fillna(0)

# Save processed dataset
df.to_csv("data/processed_network_data.csv", index=False)

print("NETHEAL AI - Data Preparation Completed")
print("---------------------------------------")
print("Total records:", len(df))
print("\nProcessed Data:")
print(df.head())

print("\nProcessed dataset saved successfully!")
