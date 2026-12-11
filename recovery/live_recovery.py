
import sys
import os
import time
import csv
import joblib
import pandas as pd

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from monitoring.network_monitor import get_network_data
from recovery.recovery_manager import attempt_recovery


# Save live anomaly events
def save_anomaly_event(data):

    file_path = "data/live_anomaly_events.csv"

    file_exists = os.path.isfile(file_path)

    fieldnames = [
        "timestamp",
        "received_rate",
        "sent_rate",
        "received_packets_rate",
        "sent_packets_rate",
        "status",
        "recovery_status"
    ]

    with open(file_path, "a", newline="") as csvfile:

        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(file_path) == 0:
            writer.writeheader()

        writer.writerow(data)


# Load trained AI model
model = joblib.load("models/anomaly_detector.pkl")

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

print("NETHEAL AI - Live Monitoring Started")
print("---------------------------------------")

previous_data = None
previous_time = None

last_recovery_time = 0
recovery_cooldown = 60

try:

    while True:

        current_data = get_network_data()
        current_time = time.time()

        if previous_data is not None:

            elapsed_time = current_time - previous_time

            if elapsed_time <= 0:
                previous_data = current_data
                previous_time = current_time
                time.sleep(5)
                continue

            received_rate = (
                current_data["bytes_received"] -
                previous_data["bytes_received"]
            ) / elapsed_time

            sent_rate = (
                current_data["bytes_sent"] -
                previous_data["bytes_sent"]
            ) / elapsed_time

            received_packets_rate = (
                current_data["packets_received"] -
                previous_data["packets_received"]
            ) / elapsed_time

            sent_packets_rate = (
                current_data["packets_sent"] -
                previous_data["packets_sent"]
            ) / elapsed_time

            live_features = pd.DataFrame([{
                "received_rate": received_rate,
                "sent_rate": sent_rate,
                "received_packets_rate": received_packets_rate,
                "sent_packets_rate": sent_packets_rate,
                "errors_in": current_data["errors_in"],
                "errors_out": current_data["errors_out"],
                "dropped_in": current_data["dropped_in"],
                "dropped_out": current_data["dropped_out"]
            }])

            prediction = model.predict(live_features[features])[0]

            print("\nNetwork reading received.")

            if prediction == -1:

                print("WARNING: Unusual network activity detected!")

                if current_time - last_recovery_time >= recovery_cooldown:

                    recovery_result = attempt_recovery()
                    last_recovery_time = time.time()

                    if recovery_result:
                        recovery_status = "Recovery check passed"
                    else:
                        recovery_status = "Manual attention required"

                else:

                    print("Recovery cooldown active. Skipping recovery.")
                    recovery_status = "Skipped - cooldown active"

                # Save anomaly event
                save_anomaly_event({
                    "timestamp": current_data["timestamp"],
                    "received_rate": received_rate,
                    "sent_rate": sent_rate,
                    "received_packets_rate": received_packets_rate,
                    "sent_packets_rate": sent_packets_rate,
                    "status": "Anomaly",
                    "recovery_status": recovery_status
                })

                print("Live anomaly event saved successfully!")

            else:

                print("Network Status: Normal")

        previous_data = current_data
        previous_time = current_time

        time.sleep(5)

except KeyboardInterrupt:

    print("\nLive monitoring stopped.")
