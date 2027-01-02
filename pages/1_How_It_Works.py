"""Direktlink auf die Hilfe. Sie ist Teil der Oberfläche (frontend/memoki.js)."""

import streamlit as st

st.session_state.start_view = "help"
st.switch_page("app.py")
