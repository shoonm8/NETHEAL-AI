# NETHEAL AI
### AI-Based Network Monitoring and Recovery System

NETHEAL AI is a Python-based project that monitors network traffic, detects unusual network activity using Machine Learning, and performs basic network health and recovery checks.

## Features

- Network monitoring using psutil.
- Network data collection every 5 seconds.
- Anomaly detection using Isolation Forest.
- Gateway connectivity checks.
- External internet connectivity checks.
- DNS resolution checks.
- Conditional DNS cache flushing.
- Recovery event logging.
- Interactive Streamlit dashboard.
- Simple and Technical dashboard modes.

## Technologies Used

- Python
- Scikit-learn
- Isolation Forest
- Streamlit
- Pandas
- Plotly
- Joblib
- Psutil

## Project Structure

- dashboard/ - Streamlit dashboard
- monitoring/ - Network monitoring and data preparation
- models/ - Machine Learning model and evaluation scripts
- recovery/ - AI detection and recovery modules
- data/ - Generated network data
- logs/ - Recovery logs

## How It Works

1. Collects network statistics every 5 seconds.
2. Processes network readings.
3. Uses Isolation Forest to detect unusual activity.
4. Checks gateway, external connectivity, and DNS.
5. Records recovery decisions and results.
6. Displays monitoring and detection information through the dashboard.

## Installation

Requirements: Ubuntu/Linux and Python 3.

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL
    cd NETHEAL_AII

Create a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Create runtime directories:

    mkdir -p data logs

## Running the Project

Open three separate terminals inside the project directory.

Terminal 1 - Network monitoring:

    python -m monitoring.network_monitor

Terminal 2 - AI detection and recovery:

    python -m recovery.live_recovery

Terminal 3 - Dashboard:

    streamlit run dashboard/app.py --server.port 8502

Open http://localhost:8502 in your browser.

## Configuration

The original project was configured for VirtualBox NAT networking and uses gateway address 10.0.2.2.

Network settings may need adjustment for other environments.

## Limitations

- An unusual network reading does not necessarily indicate a cyberattack.
- Isolation Forest is an unsupervised learning algorithm.
- Anomaly detection counts should not be treated as model accuracy.
- Gateway and external connectivity failures require manual attention in the current implementation.
- DNS cache flushing is attempted only under configured conditions.
- This project is an educational prototype, not a replacement for enterprise network security systems.

## Project Objective

To demonstrate how Machine Learning can support network monitoring, unusual activity detection, and basic network recovery checks.
