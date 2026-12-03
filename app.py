
import streamlit as st

from components.sidebar import render_sidebar
from components.header import render_header
from components.calendar import render_calendar

# Page configuration
st.set_page_config(
    page_title="Team Management",
    page_icon="👥",
    layout="wide"
)


# Load custom CSS
def load_css():
    with open("styles/main.css", encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


load_css()


# Application navigation
section = render_sidebar()


# Page content
if section == "Calendar":
    render_calendar()

elif section == "My Profile":
    render_header(
        "My Profile",
        "Manage your personal information and requests."
    )

elif section == "Administration":
    render_header(
        "Administration",
        "Manage employees, teams and schedules."
    )