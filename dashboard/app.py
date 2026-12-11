
import os
import re
import subprocess
import pandas as pd
import psutil
import plotly.express as px
import streamlit as st
from streamlit_autorefresh import st_autorefresh


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NETHEAL AI",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DESIGN THEME
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #F1F4F9;
    color: #101D32;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1500px;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101D32, #071A36);
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #101D32;
}

.stButton > button {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button p {
    color: white !important;
}

.stButton > button:hover {
    background: #0D9488;
    color: white !important;
}

section[data-testid="stSidebar"] .stButton > button {
    background: #17365F;
    border: 1px solid #294B76;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border: 1px solid #DCE5F1;
    border-radius: 14px;
    box-shadow: 0 3px 10px rgba(16,29,50,0.04);
}

div[data-testid="stMetricValue"] {
    color: #101D32;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

.netheal-card {
    background: white;
    border: 1px solid #DCE5F1;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 12px;
}

.hero {
    background: linear-gradient(110deg, #D8F8ED, #D9F3F9);
    border: 1px solid #8BE0C0;
    border-radius: 16px;
    padding: 25px;
    margin-bottom: 18px;
}

.hero h3 {
    color: #101D32;
    margin-bottom: 5px;
}

.mode-card {
    background: white;
    border: 1px solid #DCE5F1;
    border-radius: 18px;
    padding: 30px;
    min-height: 275px;
}

.technical-card {
    background: #101D32;
    color: white;
    border-radius: 15px;
    padding: 20px;
}

.technical-card h3 {
    color: white;
}

.small-caption {
    color: #64748B;
    font-size: 13px;
}


/* NETHEAL AI layout refinements */

/* Equal homepage mode cards */
.mode-card {
    height: 275px !important;
    min-height: 275px !important;
    box-sizing: border-box;
    padding: 24px !important;
    display: flex;
    flex-direction: column;
}

/* Compact sidebar */
section[data-testid="stSidebar"] {
    width: 225px !important;
    min-width: 225px !important;
}

section[data-testid="stSidebar"] > div {
    padding-top: 0.5rem !important;
}

section[data-testid="stSidebar"] .stButton > button {
    min-height: 36px !important;
    padding-top: 0.3rem !important;
    padding-bottom: 0.3rem !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.45rem;
}

/* Reduce unnecessary vertical space */
.block-container {
    padding-top: 0.7rem !important;
    padding-bottom: 0.8rem !important;
    max-width: none !important;
}

h1, h2, h3 {
    margin-top: 0.35rem !important;
    margin-bottom: 0.55rem !important;
}

div[data-testid="stPlotlyChart"] {
    margin-top: -0.2rem;
    margin-bottom: -0.2rem;
}


/* Extra compact sidebar spacing */
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top: 0.15rem !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.25rem !important;
}

section[data-testid="stSidebar"] h1 {
    font-size: 1.7rem !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] h2 {
    font-size: 1.2rem !important;
    margin: 0.15rem 0 !important;
}

section[data-testid="stSidebar"] p {
    font-size: 0.85rem !important;
    line-height: 1.2 !important;
    margin-bottom: 0.25rem !important;
}

section[data-testid="stSidebar"] h3 {
    font-size: 1rem !important;
    margin: 0.2rem 0 !important;
}

section[data-testid="stSidebar"] .stButton > button {
    min-height: 32px !important;
    padding: 0.15rem 0.5rem !important;
    font-size: 0.9rem !important;
}

section[data-testid="stSidebar"] hr {
    margin: 0.3rem 0 !important;
}


/* Separate sidebar mode heading from navigation */
section[data-testid="stSidebar"] h3 {
    margin-top: 0.9rem !important;
    margin-bottom: 0.8rem !important;
    padding-bottom: 0.15rem !important;
}
/* MOBILE-ONLY DESIGN */
@media screen and (max-width: 768px) {

    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    section[data-testid="stSidebar"] {
        width: min(78vw, 260px) !important;
        min-width: 0 !important;
    }

    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 0.75rem !important;
    }

    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    div[data-testid="stMetric"] {
        padding: 12px !important;
    }

    .netheal-card,
    .hero,
    .mode-card,
    .technical-card {
        padding: 16px !important;
        height: auto !important;
        min-height: 0 !important;
    }

    h1 {
        font-size: 1.65rem !important;
    }

    h2 {
        font-size: 1.35rem !important;
    }

    .stButton > button {
        min-height: 44px !important;
    }

    div[data-testid="stPlotlyChart"] {
        width: 100% !important;
        max-width: 100% !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FILE LOCATIONS
# ==========================================

NETWORK_FILE = "data/network_data.csv"
PROCESSED_FILE = "data/processed_network_data.csv"
ANOMALY_FILE = "data/anomaly_results.csv"
LIVE_FILE = "data/live_anomaly_events.csv"
EVALUATION_FILE = "data/evaluation_results.csv"
RECOVERY_FILE = "logs/recovery_log.txt"
MODEL_FILE = "models/anomaly_detector.pkl"


# ==========================================
# DATA FUNCTIONS
# ==========================================

def load_data(path):
    try:
        if os.path.exists(path):
            return pd.read_csv(path)
    except Exception:
        pass

    return pd.DataFrame()


def load_logs():
    try:
        if os.path.exists(RECOVERY_FILE):
            with open(RECOVERY_FILE) as file:
                return [x.strip() for x in file.readlines()]
    except Exception:
        pass

    return []


network = load_data(NETWORK_FILE)
processed = load_data(PROCESSED_FILE)
anomalies = load_data(ANOMALY_FILE)
live_events = load_data(LIVE_FILE)
evaluation = load_data(EVALUATION_FILE)
logs = load_logs()


# ==========================================
# NETWORK STATUS
# ==========================================

@st.cache_data(ttl=15)
def network_health():
    try:
        result = subprocess.run(
            ["getent", "ahosts", "google.com"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except Exception:
        return False


healthy = network_health()


@st.cache_data(ttl=30)
def network_quality():
    try:
        result = subprocess.run(
            ["ping", "-c", "5", "-i", "0.2", "-W", "2", "1.1.1.1"],
            capture_output=True,
            text=True,
            timeout=7
        )

        output = result.stdout

        loss = re.search(
            r"(\d+(?:\.\d+)?)%\s*packet loss",
            output
        )

        latency = re.search(
            r"(?:rtt|round-trip).*?=\s*[\d.]+/([\d.]+)/",
            output
        )

        return (
            loss.group(1) + "%" if loss else "Unavailable",
            latency.group(1) + " ms" if latency else "Unavailable"
        )

    except Exception:
        return "Unavailable", "Unavailable"


packet_loss, latency = network_quality()


# ==========================================
# RATE CALCULATIONS
# ==========================================

def prepare_rates(df):

    df = df.copy()

    if df.empty or "timestamp" not in df.columns:
        return df

    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    df = df.dropna(subset=["timestamp"])
    df = df.sort_values("timestamp")

    if len(df) < 2:
        return df

    elapsed = df["timestamp"].diff().dt.total_seconds()
    elapsed = elapsed.replace(0, float("nan"))

    columns = [
        "bytes_received",
        "bytes_sent",
        "packets_received",
        "packets_sent",
        "errors_in",
        "errors_out",
        "dropped_in",
        "dropped_out"
    ]

    for column in columns:

        if column in df.columns:

            difference = df[column].diff().clip(lower=0)

            if column.startswith("bytes"):
                df[column + "_rate"] = (
                    difference * 8 / elapsed / 1000000
                )
            else:
                df[column + "_rate"] = difference / elapsed

    return df.replace([float("inf"), float("-inf")], 0)


rates = prepare_rates(network)


def latest_rate(column):

    if not rates.empty and column in rates.columns:
        value = rates[column].iloc[-1]

        if pd.notna(value):
            return float(value)

    return None


def display_rate(value):

    if value is None:
        return "Unavailable"

    return f"{value:.2f} Mbps"


# ==========================================
# INTERFACES AND EVENTS
# ==========================================

interfaces = {
    name: info
    for name, info in psutil.net_if_stats().items()
    if name != "lo"
}

if not live_events.empty and "status" in live_events.columns:
    live_anomalies = live_events[
        live_events["status"] == "Anomaly"
    ]
else:
    live_anomalies = pd.DataFrame()


latest_event = (
    live_events.iloc[-1]
    if not live_events.empty
    else None
)


# ==========================================
# SESSION STATE
# ==========================================

if "mode" not in st.session_state:
    st.session_state.mode = None

if "page" not in st.session_state:
    st.session_state.page = "Overview"


def choose_mode(mode):
    st.session_state.mode = mode
    st.session_state.page = "Overview"
    st.rerun()


def switch_mode():
    st.session_state.mode = None
    st.session_state.page = "Overview"
    st.rerun()


def navigate(page):
    st.session_state.page = page
    st.rerun()


# ==========================================
# WELCOME SCREEN
# ==========================================

if st.session_state.mode is None:

    st.markdown("""
    <div style="text-align:center;padding:35px 5px;">
        <h1 style="font-size:45px;">🌐 NETHEAL AI</h1>
        <p style="font-size:18px;color:#64748B;">
        Welcome to NETHEAL AI
        </p>
        <p style="font-size:17px;">
        Choose how you want to explore your network.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.markdown("""
        <div class="mode-card">
            <h2>👥 Simple Mode</h2>
            <h4>For everyone</h4>
            <p>Understand your network in simple terms.</p>
            <p>Discover network problems and see
            how NETHEAL AI responds.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Start Easy View →",
            key="simple_start",
            use_container_width=True
        ):
            choose_mode("simple")

    with col2:

        st.markdown("""
        <div class="mode-card">
            <h2>💻 Technical Mode</h2>
            <h4>For professionals</h4>
            <p>Explore detailed network performance
            and AI insights.</p>
            <p>Monitor traffic, anomalies and recovery.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Start Advanced View →",
            key="technical_start",
            use_container_width=True
        ):
            choose_mode("technical")

    st.markdown("""
    <p style="text-align:center;color:#64748B;margin-top:35px;">
    You can always switch modes later.
    </p>
    """, unsafe_allow_html=True)

    st.stop()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    # NETHEAL AI branding - shown only once
    st.markdown("""
    <div style="text-align:center;padding:3px 5px 6px;">
        <h1 style="color:#20C7E8;">🛡️</h1>
        <h2 style="color:white;">NETHEAL AI</h2>
        <p style="color:#28D5D5;">Smart. Self-Healing.<br>Always On.</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Active mode - shown only once
    if st.session_state.mode == "simple":
        st.markdown(
            "<h3 style='text-align:center; margin:8px 0 12px 0;'>👥 Simple Mode</h3>",
            unsafe_allow_html=True
        )
        pages = [
            "Overview",
            "Network Health",
            "Problem & Solution",
            "Recent Activities"
        ]
    else:
        st.markdown(
            "<h3 style='text-align:center; margin:8px 0 12px 0;'>💻 Technical Mode</h3>",
            unsafe_allow_html=True
        )
        pages = [
            "Overview",
            "Network Analytics",
            "AI Detection",
            "Recovery Logs",
            "Diagnostics"
        ]

    for page in pages:
        if st.button(page, key="nav_" + page, use_container_width=True):
            navigate(page)

    st.divider()

    if healthy:
        st.success("● System Connected")
    else:
        st.error("● Connection Problem")

    if st.button("↔ Switch Mode", use_container_width=True):
        switch_mode()


# ==========================================
# SIMPLE MODE
# ==========================================

if st.session_state.mode == "simple":

    page = st.session_state.page

    if page == "Overview":

        st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
        st.markdown("## Good evening!")
        st.caption("Here's what's happening with your network.")

        if healthy:

            st.markdown("""
            <div class="hero">
                <h3>🟢 Your network is reachable!</h3>
                NETHEAL AI is keeping an eye on your connection.
            </div>
            """, unsafe_allow_html=True)

        else:

            st.error(
                "Your network connection may have a problem."
            )

        st.subheader("Network Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Data In",
            display_rate(latest_rate("bytes_received_rate"))
        )

        c2.metric(
            "Data Out",
            display_rate(latest_rate("bytes_sent_rate"))
        )

        c3.metric("Response Time", latency)

        c4.metric("Lost Data", packet_loss)

        st.divider()

        left, right = st.columns([1.5, 1])

        with left:

            st.subheader("What Happened & How We Fixed It")

            if latest_event is not None:
                status = str(latest_event.get("status", "Unknown"))
                recovery = str(latest_event.get("recovery_status", "Unknown"))

                st.write("**1. What happened?**")
                if status == "Anomaly":
                    st.warning("NETHEAL AI detected unusual network activity.")
                else:
                    st.success("No unusual network activity was detected.")

                st.write("**2. What did NETHEAL AI do?**")
                st.info("NETHEAL AI checked the recovery status of the network.")

                st.write("**3. What was the result?**")
                if "cooldown" in recovery.lower():
                    st.warning("Automatic recovery was skipped because the cooldown was active. No repair was performed.")
                elif "DNS resolution restored" in recovery:
                    st.success("The DNS problem was successfully fixed.")
                elif "Manual attention required" in recovery:
                    st.error("The network problem requires manual attention.")
                elif "No repair needed" in recovery:
                    st.success("The network was healthy. No repair was needed.")
                else:
                    st.info(recovery)
            else:
                st.info("No network events have been recorded yet.")

        with right:

            st.subheader("Recent Activities")
            if logs:
                for entry in reversed(logs[-5:]):
                    st.write("✓ " + entry)
            else:
                st.info("No recent activities.")

        st.divider()

        st.subheader("Recent Network Activity")

        if not rates.empty and len(rates) > 1:

            chart = rates.tail(40)

            available = [
                x for x in [
                    "bytes_received_rate",
                    "bytes_sent_rate"
                ]
                if x in chart.columns
            ]

            if available:

                fig = px.line(
                    chart,
                    x="timestamp",
                    y=available,
                    title="Incoming and Outgoing Traffic"
                )

                fig.update_layout(
                    paper_bgcolor="white",
                    plot_bgcolor="white"
                )

                st.plotly_chart(fig, width="stretch")

        else:
            st.info("Waiting for network readings.")

    elif page == "Network Health":

        st.title("Network Health")
        st.caption("A simple view of your current connection.")

        if healthy:
            st.success("DNS connectivity is available.")
            st.caption("NETHEAL AI successfully reached the DNS service.")
        else:
            st.error("DNS connectivity check failed.")

        c1, c2 = st.columns(2)
        c1.metric("Response Time", latency)
        c2.metric("Packet Loss", packet_loss)

        st.subheader("Network Interfaces")
        if interfaces:
            for name, info in interfaces.items():
                with st.container(border=True):
                    st.write("**Interface:**", name)
                    st.write("**Status:**", "Active" if info.isup else "Inactive")
                    st.write("**Adapter link speed:**", str(info.speed) + " Mbps")
                    st.caption("Adapter link speed is not your actual internet speed.")
        else:
            st.info("No network interfaces found.")

    elif page == "Problem & Solution":

        st.title("Problem & Solution")
        st.caption("What the AI detected and what happened afterward.")

        if latest_event is not None:
            status = str(latest_event.get("status", "Unknown"))
            recovery = str(latest_event.get("recovery_status", "Unknown"))

            st.subheader("Latest AI Detection")
            st.write("**Event time:**", latest_event.get("timestamp", "Unavailable"))

            if status.lower() == "anomaly":
                st.warning("Unusual network activity was detected.")
            else:
                st.success("No anomaly was reported in the latest event.")

            st.subheader("Recovery Result")
            if "cooldown" in recovery.lower():
                st.warning("Recovery was skipped because cooldown was active. No repair was performed.")
            elif "no repair needed" in recovery.lower() or "healthy" in recovery.lower():
                st.success("Connectivity check reported a healthy network. No repair was needed.")
            elif "restored" in recovery.lower():
                st.success(recovery)
            elif "manual" in recovery.lower():
                st.error(recovery)
            else:
                st.info(recovery)
        else:
            st.info("No live AI events have been recorded yet.")

        st.subheader("Recent Recovery History")
        shown = set()
        for entry in reversed(logs):
            message = entry.split(" - ", 1)[-1].strip()
            if message not in shown:
                shown.add(message)
                st.write("• " + entry)
            if len(shown) >= 7:
                break

    elif page == "Recent Activities":

        st.title("Recent Activities")
        st.caption("Recent AI detections and network recovery checks.")

        st.subheader("Recent Recovery Checks")
        shown = set()
        for entry in reversed(logs):
            message = entry.split(" - ", 1)[-1].strip()
            if message not in shown:
                shown.add(message)
                st.write("• " + entry)
            if len(shown) >= 8:
                break

        st.divider()
        st.subheader("Recent AI Events")
        if not live_events.empty:
            display_events = live_events.tail(30).iloc[::-1][["timestamp", "received_rate", "sent_rate", "status", "recovery_status"]].copy()
            display_events.columns = ["Time", "Data In", "Data Out", "AI Status", "Recovery"]
            display_events["Data In"] = display_events["Data In"].round(2)
            display_events["Data Out"] = display_events["Data Out"].round(2)

            st.dataframe(
                display_events,
                width="stretch",
                hide_index=True
            )
        else:
            st.info("No live AI events are available yet.")

    elif page == "Settings":

        st.title("Settings")

        st.write("Current mode: Simple Mode")
        st.write("Automatic refresh: 5 seconds")

        if st.button("Switch to Technical Mode"):
            choose_mode("technical")


# ==========================================
# TECHNICAL MODE
# ==========================================

elif st.session_state.mode == "technical":

    page = st.session_state.page

    if page == "Overview" or page == "Network Analytics":

        st.title("Network Analytics")
        st.caption("Detailed insights into your network performance.")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Bytes Received", latest_rate("bytes_received_rate") or "Unavailable")
        c2.metric("Bytes Sent", latest_rate("bytes_sent_rate") or "Unavailable")
        c3.metric("Latency", latency)
        c4.metric("Packet Loss", packet_loss)

        if not rates.empty and len(rates) > 1:

            chart = rates.tail(100)

            st.subheader("Incoming vs Outgoing Traffic")

            columns = [
                x for x in [
                    "bytes_received_rate",
                    "bytes_sent_rate"
                ]
                if x in chart.columns
            ]

            if columns:

                fig = px.line(
                    chart,
                    x="timestamp",
                    y=columns,
                    labels={
                        "value": "Mbps",
                        "timestamp": "Time",
                        "variable": "Traffic Direction",
                        "bytes_received_rate": "Incoming Traffic",
                        "bytes_sent_rate": "Outgoing Traffic"
                    }
                )

                st.plotly_chart(fig, width="stretch")

            packet_columns = [
                x for x in [
                    "packets_received_rate",
                    "packets_sent_rate"
                ]
                if x in chart.columns
            ]

            if packet_columns:

                st.subheader("Packet Activity")

                fig = px.line(
                    chart,
                    x="timestamp",
                    y=packet_columns,
                    labels={
                        "value": "Packets per second",
                        "timestamp": "Time",
                        "packets_received_rate": "Incoming Packets",
                        "packets_sent_rate": "Outgoing Packets"
                    }
                )

                st.plotly_chart(fig, width="stretch")

            error_columns = [
                x for x in [
                    "errors_in_rate",
                    "errors_out_rate",
                    "dropped_in_rate",
                    "dropped_out_rate"
                ]
                if x in chart.columns
            ]

            if error_columns:

                st.subheader("Errors & Dropped Packets")

                fig = px.line(
                    chart,
                    x="timestamp",
                    y=error_columns,
                    labels={
                        "timestamp": "Time",
                        "value": "Events per second",
                        "errors_in_rate": "Incoming Errors",
                        "errors_out_rate": "Outgoing Errors",
                        "dropped_in_rate": "Incoming Dropped Packets",
                        "dropped_out_rate": "Outgoing Dropped Packets"
                    }
                )

                fig.for_each_trace(lambda trace: trace.update(name={
                    "errors_in_rate": "Incoming Errors",
                    "errors_out_rate": "Outgoing Errors",
                    "dropped_in_rate": "Incoming Dropped Packets",
                    "dropped_out_rate": "Outgoing Dropped Packets"
                }.get(trace.name, trace.name)))

                st.plotly_chart(fig, width="stretch")

        else:
            st.info("Waiting for enough readings to create graphs.")

        st.caption(
            "Traffic and packet rates are calculated from actual "
            "network counter differences."
        )

        st.divider()

        st.subheader("Network Quality")

        c1, c2 = st.columns(2)

        c1.metric("Packet Loss", packet_loss)
        c2.metric("Current Latency", latency)

        st.caption(
            "These are current ping measurements. Historical "
            "latency and packet-loss charts are not available yet."
        )

    elif page == "AI Detection":

        st.title("AI Anomaly Detection")

        if not live_events.empty:

            st.subheader("Live AI Events")

            display_live = live_events.tail(100).iloc[::-1].copy()

            display_live = display_live.rename(columns={
                "timestamp": "Time",
                "received_rate": "Incoming Rate",
                "sent_rate": "Outgoing Rate",
                "received_packets_rate": "Incoming Packets",
                "sent_packets_rate": "Outgoing Packets",
                "status": "AI Status",
                "recovery_status": "Recovery Status"
            })

            numeric_columns = display_live.select_dtypes(include="number").columns
            display_live[numeric_columns] = display_live[numeric_columns].round(2)

            preferred_columns = [
                "Time",
                "Incoming Rate",
                "Outgoing Rate",
                "AI Status",
                "Recovery Status"
            ]

            display_live = display_live[
                [col for col in preferred_columns if col in display_live.columns]
            ]

            st.dataframe(
                display_live,
                width="stretch",
                hide_index=True
            )

        else:
            st.info("No live AI events available.")

        if not anomalies.empty:

            st.subheader("Historical AI Results")

            display_anomalies = anomalies.tail(100).iloc[::-1].copy()

            display_anomalies = display_anomalies.rename(columns={
                "timestamp": "Time",
                "bytes_sent": "Bytes Sent",
                "bytes_received": "Bytes Received",
                "packets_sent": "Packets Sent",
                "packets_received": "Packets Received",
                "errors_in": "Incoming Errors",
                "errors_out": "Outgoing Errors",
                "dropped_in": "Incoming Dropped",
                "dropped_out": "Outgoing Dropped",
                "anomaly": "Anomaly Score",
                "status": "AI Status"
            })

            preferred_columns = [
                "Time",
                "Bytes Received",
                "Bytes Sent",
                "Packets Received",
                "Packets Sent"
            ]

            display_anomalies = display_anomalies[
                [col for col in preferred_columns if col in display_anomalies.columns]
            ]

            st.dataframe(
                display_anomalies,
                width="stretch",
                hide_index=True
            )

        if not anomalies.empty and "status" in anomalies.columns:

            summary = (
                anomalies["status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Count")
            )

            fig = px.bar(
                summary,
                x="Status",
                y="Count",
                title="Normal vs Anomalous Readings"
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Model Information")

        if os.path.exists(MODEL_FILE):

            try:
                import joblib
                model = joblib.load(MODEL_FILE)

                st.success("Trained model found.")
                st.write("Model type:", type(model).__name__)

            except Exception:
                st.warning("Model file could not be inspected.")

        else:
            st.warning("Model file unavailable.")

        if not evaluation.empty:

            st.subheader("Model Evaluation")

            display_evaluation = evaluation.tail(30).copy()

            display_evaluation = display_evaluation.rename(columns={
                "timestamp": "Time",
                "bytes_received": "Bytes Received",
                "bytes_sent": "Bytes Sent",
                "packets_received": "Packets Received",
                "packets_sent": "Packets Sent"
            })

            preferred_columns = [
                "Time",
                "Bytes Received",
                "Bytes Sent",
                "Packets Received",
                "Packets Sent"
            ]

            display_evaluation = display_evaluation[
                [col for col in preferred_columns if col in display_evaluation.columns]
            ]

            st.dataframe(
                display_evaluation,
                width="stretch",
                hide_index=True
            )

    elif page == "Recovery Logs":

        st.title("Recovery Operations")

        if logs:

            recent_logs = logs[-200:]
            grouped_logs = {}

            for entry in reversed(recent_logs):
                parts = entry.split(" - ", 1)

                if len(parts) == 2:
                    timestamp, message = parts
                else:
                    timestamp, message = "", entry

                if message not in grouped_logs:
                    grouped_logs[message] = {
                        "timestamp": timestamp,
                        "count": 0
                    }

                grouped_logs[message]["count"] += 1

            for message, details in list(grouped_logs.items())[:10]:
                st.write(f"• {details['timestamp']} - {message}")

                if details["count"] > 1:
                    st.caption(
                        f"Repeated {details['count']} times in the recent log."
                    )

        else:
            st.info("No recovery logs available.")

        if not live_events.empty:

            st.subheader("AI Recovery Events")

            display_recovery = live_events.tail(50).iloc[::-1].copy()

            display_recovery = display_recovery.rename(columns={
                "timestamp": "Time",
                "received_rate": "Incoming Rate",
                "sent_rate": "Outgoing Rate",
                "status": "AI Status",
                "recovery_status": "Recovery Status"
            })

            preferred_columns = [
                "Time",
                "Incoming Rate",
                "Outgoing Rate",
                "AI Status",
                "Recovery Status"
            ]

            display_recovery = display_recovery[
                [col for col in preferred_columns if col in display_recovery.columns]
            ]

            numeric_columns = display_recovery.select_dtypes(include="number").columns
            display_recovery[numeric_columns] = display_recovery[numeric_columns].round(2)

            st.dataframe(
                display_recovery,
                width="stretch",
                hide_index=True
            )

    elif page == "Diagnostics":

        st.title("Network Diagnostics")

        c1, c2 = st.columns(2)

        c1.metric(
            "DNS Connectivity",
            "Available" if healthy else "Problem"
        )

        c2.metric("Packet Loss", packet_loss)

        st.subheader("Network Interfaces")

        rows = []

        for name, info in interfaces.items():

            rows.append({
                "Interface": name,
                "Status": "Connected" if info.isup else "Disconnected",
                "Speed (Mbps)": info.speed,
                "MTU": info.mtu
            })

        if rows:
            st.dataframe(
                pd.DataFrame(rows),
                width="stretch",
                hide_index=True
            )

        st.subheader("Network Counters")

        if not network.empty:

            display_network = network.tail(20).iloc[::-1].copy()

            display_network = display_network.rename(columns={
                "timestamp": "Time",
                "bytes_received": "Bytes Received",
                "bytes_sent": "Bytes Sent",
                "packets_received": "Packets Received",
                "packets_sent": "Packets Sent"
            })

            preferred_columns = [
                "Time",
                "Bytes Received",
                "Bytes Sent",
                "Packets Received",
                "Packets Sent"
            ]

            display_network = display_network[
                [col for col in preferred_columns if col in display_network.columns]
            ]

            st.dataframe(
                display_network,
                width="stretch",
                hide_index=True
            )

    elif page == "Settings":

        st.title("Technical Settings")

        st.write("Current mode: Technical Mode")
        st.write("Automatic refresh: 5 seconds")

        if st.button("Switch to Simple Mode"):
            choose_mode("simple")


# ==========================================
# AUTO REFRESH
# ==========================================

st_autorefresh(
    interval=5000,
    key="netheal_refresh"
)
