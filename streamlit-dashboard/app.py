import json
import os
import smtplib
from datetime import datetime
from email.message import EmailMessage

import pandas as pd
import plotly.express as px
import streamlit as st
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="IoT Live Monitoring", page_icon="🌡️", layout="wide")
st.title("🌡️ IoT Live Monitoring Dashboard")
st.caption("Azure IoT Hub | Stream Analytics | Blob Storage")

CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
CONTAINER_NAME = os.getenv("AZURE_BLOB_CONTAINER", "telemetry-archive")
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")


def send_email_alert(subject: str, message: str) -> bool:
    if not EMAIL_ADDRESS or not EMAIL_APP_PASSWORD:
        st.warning("Email alert credentials are not configured.")
        return False
    try:
        email = EmailMessage()
        email["Subject"] = subject
        email["From"] = EMAIL_ADDRESS
        email["To"] = EMAIL_ADDRESS
        email.set_content(message)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
            server.send_message(email)
        return True
    except Exception as exc:
        st.error(f"Email sending failed: {exc}")
        return False


@st.cache_data(ttl=5)
def load_data() -> pd.DataFrame:
    if not CONNECTION_STRING:
        raise ValueError("AZURE_STORAGE_CONNECTION_STRING is not configured.")
    service = BlobServiceClient.from_connection_string(CONNECTION_STRING)
    container = service.get_container_client(CONTAINER_NAME)
    blobs = list(container.list_blobs(name_starts_with="telemetry/"))
    records = []
    for blob in sorted(
        blobs, key=lambda item: item.last_modified or datetime.min, reverse=True
    )[:30]:
        content = container.download_blob(blob.name).readall().decode("utf-8")
        for line in content.splitlines():
            if line.strip():
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    if not records:
        return pd.DataFrame()
    df = pd.DataFrame(records)
    if "EventProcessedUtcTime" in df.columns:
        df["EventProcessedUtcTime"] = pd.to_datetime(
            df["EventProcessedUtcTime"], errors="coerce"
        )
    for column in ("temperature", "humidity"):
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    required = {"temperature", "humidity"}
    if not required.issubset(df.columns):
        raise ValueError("Blob records must contain temperature and humidity fields.")
    return df.dropna(subset=["temperature", "humidity"])


try:
    df = load_data()
    if df.empty:
        st.warning("No telemetry data found yet.")
    else:
        latest = df.iloc[-1]
        temperature = float(latest["temperature"])
        humidity = float(latest["humidity"])

        alerts = []
        if temperature > 35:
            alerts.append(f"High Temperature: {temperature:.2f} °C")
        if humidity > 60:
            alerts.append(f"High Humidity: {humidity:.2f} %")

        if "alert_active" not in st.session_state:
            st.session_state.alert_active = False
        if alerts and not st.session_state.alert_active:
            body = (
                "IoT Smart Monitoring System Alert!\n\n"
                + "\n".join(alerts)
                + "\n\nPlease check your IoT environment."
            )
            if send_email_alert("IoT Sensor Warning Alert", body):
                st.session_state.alert_active = True
                st.warning("Email alert sent.")
        elif not alerts:
            st.session_state.alert_active = False

        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temperature", f"{temperature:.2f} °C")
        col2.metric("💧 Humidity", f"{humidity:.2f} %")
        col3.metric("📊 Total Records", len(df))
        st.divider()

        if "EventProcessedUtcTime" in df.columns:
            st.subheader("Temperature Monitoring")
            st.plotly_chart(
                px.line(df, x="EventProcessedUtcTime", y="temperature",
                        title="Temperature Over Time"),
                use_container_width=True,
            )
            st.subheader("Humidity Monitoring")
            st.plotly_chart(
                px.line(df, x="EventProcessedUtcTime", y="humidity",
                        title="Humidity Over Time"),
                use_container_width=True,
            )

        st.subheader("Recent Sensor Data")
        sort_column = (
            "EventProcessedUtcTime"
            if "EventProcessedUtcTime" in df.columns
            else df.columns[0]
        )
        st.dataframe(
            df.tail(20).sort_values(sort_column, ascending=False),
            use_container_width=True,
        )
        if "EventProcessedUtcTime" in latest.index:
            st.caption(f"Last data timestamp: {latest['EventProcessedUtcTime']}")
except Exception as exc:
    st.error(f"Dashboard error: {exc}")

st.caption("Azure IoT Smart Monitoring System")
