
import os
import time
import socket
import subprocess
from datetime import datetime


GATEWAY = "10.0.2.2"
EXTERNAL_IPS = ["1.1.1.1", "8.8.8.8"]
DNS_TEST_HOST = "google.com"


def check_gateway():

    try:
        result = subprocess.run(
            ["ping", "-c", "2", "-W", "2", GATEWAY],
            capture_output=True,
            text=True,
            timeout=6
        )

        return result.returncode == 0

    except (subprocess.TimeoutExpired, OSError):
        return False


def check_external_connection():

    for address in EXTERNAL_IPS:

        try:
            connection = socket.create_connection(
                (address, 443),
                timeout=3
            )

            connection.close()
            return True

        except OSError:
            continue

    return False


def check_dns():

    try:
        result = subprocess.run(
            ["getent", "ahosts", DNS_TEST_HOST],
            capture_output=True,
            text=True,
            timeout=5
        )

        return result.returncode == 0 and bool(result.stdout.strip())

    except (subprocess.TimeoutExpired, OSError):
        return False


def check_network():

    if (
        check_gateway()
        and check_external_connection()
        and check_dns()
    ):
        return "Network connection is working"

    return "Network connection problem detected"


def save_recovery_log(message):

    os.makedirs("logs", exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open("logs/recovery_log.txt", "a") as file:
        file.write(f"{timestamp} - {message}\n")


def attempt_recovery():

    print("Starting recovery procedure...")

    if check_network() == "Network connection is working":

        print("Connection is healthy. No repair needed.")

        save_recovery_log(
            "Network connection is healthy. No repair needed."
        )

        return True

    print("Network problem detected. Diagnosing...")

    if not check_gateway():

        message = "Gateway unreachable. Manual attention required."

        print(message)
        save_recovery_log(message)

        return False

    print("Gateway is reachable.")

    if not check_external_connection():

        message = (
            "Gateway is reachable, but external connectivity failed. "
            "Manual attention required."
        )

        print(message)
        save_recovery_log(message)

        return False

    print("External internet connection is working.")

    if check_dns():

        print("DNS is working. Connection is healthy.")

        save_recovery_log(
            "Connectivity checks passed. No repair needed."
        )

        return True

    print("DNS problem detected. Attempting DNS cache recovery...")

    try:
        result = subprocess.run(
            ["resolvectl", "flush-caches"],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode != 0:

            message = "DNS cache recovery command failed."

            print(message)
            save_recovery_log(message)

            return False

    except (subprocess.TimeoutExpired, OSError):

        message = "Unable to execute DNS recovery command."

        print(message)
        save_recovery_log(message)

        return False

    for attempt in range(3):

        print("Checking DNS... Attempt", attempt + 1)

        time.sleep(2)

        if check_dns():

            message = (
                "DNS resolution restored after cache recovery."
            )

            print(message)
            save_recovery_log(message)

            return True

    message = "DNS problem persists. Manual attention required."

    print(message)
    save_recovery_log(message)

    return False


if __name__ == "__main__":

    print("NETHEAL AI - Recovery Manager")
    print("---------------------------------------")

    status = check_network()

    print("Network Status:", status)

    save_recovery_log(status)

    print("Recovery log saved successfully!")
