import streamlit as st
import requests
import pandas as pd

Api_url = "http://localhost:8000"

def analytics_by_month_tab():
    if st.button("Get Monthly Analytics"):
        response = requests.get(f"{Api_url}/analytics_by_month/")
        response = response.json()
        data = {
            "Month": [row["month"] for row in response],
            "Total Expense": [row["total"] for row in response]
        }
        df = pd.DataFrame(data)
        df["Month"] = pd.to_datetime(df["Month"]).dt.strftime("%B")
        st.title("Monthly Expense Summary")
        st.bar_chart(
            data=df.set_index("Month")["Total Expense"],
            use_container_width=True
        )
        df["Total Expense"] = df["Total Expense"].map("{:.2f}".format)
        st.table(df)