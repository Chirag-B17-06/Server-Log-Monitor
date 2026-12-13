
import streamlit as st
import pandas as pd
import requests
import os
from datetime import datetime

from log_analyzer import analyze_logs

LOG_FILE = "logs/server.log"

st.set_page_config(
    page_title="Server Monitor",
    page_icon="🖥️",
    layout="wide"
)

st.title("🖥️ Server Log Monitoring System")
st.caption("Automated DevOps monitoring and alert dashboard")

if "sent_alerts" not in st.session_state:
    st.session_state.sent_alerts = set()

if not os.path.exists(LOG_FILE):
    st.error("Server log file not found.")
    st.stop()

with open(LOG_FILE, "r") as f:
    lines = f.readlines()

counts, critical_logs = analyze_logs(LOG_FILE)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Logs", len(lines))
col2.metric("Warnings", counts["WARNING"])
col3.metric("Errors", counts["ERROR"])
col4.metric("Critical Errors", counts["CRITICAL"])

st.subheader("Log Analysis")

df = pd.DataFrame(
    list(counts.items()),
    columns=["Log Type", "Count"]
)

st.bar_chart(df.set_index("Log Type"))

st.subheader("Recent Server Logs")

st.code("".join(lines[-10:]))

st.subheader("Critical Error Alerts")

if critical_logs:
    for log in critical_logs:
        st.error(log)
else:
    st.success("No critical errors detected.")

if st.button("Scan Logs and Send Alerts"):
    webhook = os.getenv("SLACK_WEBHOOK_URL")

    new_alerts = [
        log for log in critical_logs
        if log not in st.session_state.sent_alerts
    ]

    if not new_alerts:
        st.info("No new critical alerts to send.")

    elif not webhook:
        st.warning(
            "Slack webhook is not configured. "
            "Set SLACK_WEBHOOK_URL first."
        )

    else:
        message = (
            "🚨 SERVER CRITICAL ALERT\n"
            + "\n".join(new_alerts)
        )

        try:
            response = requests.post(
                webhook,
                json={"text": message},
                timeout=10
            )
            response.raise_for_status()

            st.session_state.sent_alerts.update(new_alerts)
            st.success("Critical alert sent to Slack!")

        except requests.RequestException as error:
            st.error(f"Slack notification failed: {error}")

if st.button("Generate Test Critical Error"):
    with open(LOG_FILE, "a") as f:
        f.write(
            f"{datetime.now():%Y-%m-%d %H:%M:%S} "
            "CRITICAL Test server failure detected\n"
        )

    st.rerun()
