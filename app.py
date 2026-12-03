
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Team Management",
    page_icon="👥",
    layout="wide"
)

# Application title
st.title("Team Management")

# Navigation menu
section = st.sidebar.radio(
    "Navigation",
    ["Calendar", "My Profile", "Administration"],
    index=0
)

# Display selected section
if section == "Calendar":
    st.header("Calendar")
    st.write("Team schedules, holidays and shifts.")

elif section == "My Profile":
    st.header("My Profile")
    st.write("Your personal information and requests.")

elif section == "Administration":
    st.header("Administration")
    st.write("Team management and pending requests.")