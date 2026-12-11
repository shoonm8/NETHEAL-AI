
import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest

# Load processed dataset
df = pd.read_csv("data/processed_network_data.csv")

# Select features for machine learning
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

X = df[features]

# Create Isolation Forest model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# Train the model
model.fit(X)

# Detect anomalies
predictions = model.predict(X)

# Save results
df["anomaly"] = predictions

df["status"] = df["anomaly"].map({
    1: "Normal",
    -1: "Anomaly"
})

df.to_csv("data/anomaly_results.csv", index=False)

# Save trained model
joblib.dump(model, "models/anomaly_detector.pkl")

print("NETHEAL AI - Anomaly Detection Model")
print("---------------------------------------")
print("Model training completed!")

print("\nNormal Records:",
      (predictions == 1).sum())

print("Anomalies Detected:",
      (predictions == -1).sum())

print("\nModel saved successfully!")
