import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

# Load processed data
df = pd.read_csv("data/processed_network_data.csv")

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

X = df[features]

# Split data: 80% training, 20% testing
X_train, X_test = train_test_split(
    X,
    test_size=0.20,
    random_state=42,
    shuffle=False
)

# Create model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# Train only on training data
model.fit(X_train)

# Test on unseen records
predictions = model.predict(X_test)

# Count results
normal = (predictions == 1).sum()
anomalies = (predictions == -1).sum()

print("NETHEAL AI - Model Testing")
print("---------------------------------------")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Normal records:", normal)
print("Anomalies detected:", anomalies)

# Save updated model
joblib.dump(model, "models/anomaly_detector.pkl")

print("\nModel testing completed!")
print("Model saved successfully!")
