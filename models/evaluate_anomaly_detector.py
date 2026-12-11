import pandas as pd
import joblib

# Load processed data
df = pd.read_csv("data/processed_network_data.csv")

# Select testing records (last 20%)
test_data = df.iloc[int(len(df) * 0.80):].copy()

# Load trained model
model = joblib.load("models/anomaly_detector.pkl")

# Select features
features = [
    "received_rate",
    "sent_rate",
    "received_packets_rate",
    "sent_packets_rate",
    "errors_in",
    "errors_out",
    "dropped_in",
    "dropped_out"
]

X_test = test_data[features]

# Predict anomalies
predictions = model.predict(X_test)

# Add results
test_data["anomaly"] = predictions

test_data["status"] = test_data["anomaly"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Save evaluation results
test_data.to_csv(
    "data/evaluation_results.csv",
    index=False
)

# Display summary
print("NETHEAL AI - Evaluation Report")
print("---------------------------------------")
print("Testing records:", len(test_data))
print("Normal records:", (predictions == 1).sum())
print("Anomalies detected:", (predictions == -1).sum())

print("\nEvaluation report saved successfully!")
