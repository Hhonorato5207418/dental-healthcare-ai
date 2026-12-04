
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dental Healthcare AI",
    page_icon="🦷",
    layout="wide"
)

st.title("🦷 Dental Healthcare AI")
st.subheader("Dental Clinic Management Dashboard")

st.info("Demonstration using synthetic data.")

data = pd.DataFrame({
    "Day": ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday"],
    "Patients": [18, 22, 19, 25, 24, 20],
    "Surgeries": [5, 8, 6, 9, 7, 7],
    "Revenue": [4500, 5800, 4200,
                6500, 5950, 5500]
})

col1, col2, col3 = st.columns(3)

col1.metric(
    "Patients",
    int(data["Patients"].sum())
)

col2.metric(
    "Surgeries",
    int(data["Surgeries"].sum())
)

col3.metric(
    "Revenue",
    f"R$ {data['Revenue'].sum():,.2f}"
)

st.divider()

st.subheader("Patient Attendance")
st.bar_chart(data.set_index("Day")["Patients"])

st.subheader("Surgical Production")
st.bar_chart(data.set_index("Day")["Surgeries"])

st.subheader("Financial Performance")
st.line_chart(data.set_index("Day")["Revenue"])

st.subheader("Clinical Data")
st.dataframe(data, use_container_width=True)

st.divider()

st.caption(
    "Dental Healthcare AI | "
    "Open-source healthcare management project"
)
