import streamlit as st
from datetime import datetime
import requests
from add_update_ui import add_update_tab
from anlatics_by_category import analytics_by_category_tab
from analytics_by_month import analytics_by_month_tab

st.title("Expense Management System")
tab1,tab2,tab3=st.tabs(["Add/update","Analytics By Category","Analytics By Month"])
with tab1:
    add_update_tab()
with tab2:
    analytics_by_category_tab()
with tab3:
    analytics_by_month_tab()

      