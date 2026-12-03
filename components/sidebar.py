
import streamlit as st


def render_sidebar():

    st.sidebar.title("Team Management")

    section = st.sidebar.radio(
        "Navigation",
        ["Calendar", "My Profile", "Administration"],
        label_visibility="collapsed"
    )

    return section