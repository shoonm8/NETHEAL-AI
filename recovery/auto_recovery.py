import pandas as pd
import joblib
from recovery_manager import check_network, save_recovery_log


def detect_network_anomaly():

    df = pd.read_csv("data/processed_network_data.csv")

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

    model = joblib.load("models/anomaly_detector.pkl")

    latest_data = df[features].tail(1)

    prediction = model.predict(latest_data)[0]

    return prediction


if __name__ == "__main__":

    print("NETHEAL AI - Automatic Recovery System")
    print("---------------------------------------")

    prediction = detect_network_anomaly()

    if prediction == -1:

        print("WARNING: Network anomaly detected!")

        print("Starting network diagnosis...")

        status = check_network()

        print("Network Status:", status)

        save_recovery_log(
            "Anomaly detected. " + status
        )

        print("Diagnostic result saved!")

    else:

        print("Network status: Normal")
        print("No recovery action required.")

        save_recovery_log(
            "Network status normal. No action required."
        )
