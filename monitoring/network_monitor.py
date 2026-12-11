
import psutil
import time
import csv
import os
from datetime import datetime


def get_network_data():
    stats = psutil.net_io_counters()

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "bytes_sent": stats.bytes_sent,
        "bytes_received": stats.bytes_recv,
        "packets_sent": stats.packets_sent,
        "packets_received": stats.packets_recv,
        "errors_in": stats.errin,
        "errors_out": stats.errout,
        "dropped_in": stats.dropin,
        "dropped_out": stats.dropout
    }


if __name__ == "__main__":

    file_path = "data/network_data.csv"

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as csvfile:

        fieldnames = [
            "timestamp",
            "bytes_sent",
            "bytes_received",
            "packets_sent",
            "packets_received",
            "errors_in",
            "errors_out",
            "dropped_in",
            "dropped_out"
        ]

        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(file_path) == 0:
            writer.writeheader()

        print("NETHEAL AI - Data Collection Started")

        try:
            while True:
                data = get_network_data()

                writer.writerow(data)
                csvfile.flush()

                print("Network data saved successfully!")
                print(data)

                time.sleep(5)

        except KeyboardInterrupt:
            print("\nData collection stopped.")
