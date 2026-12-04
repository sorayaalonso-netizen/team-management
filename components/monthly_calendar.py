
import streamlit as st
import calendar


def render_monthly_calendar():

    year = 2026
    month = 12

    month_name = calendar.month_name[month]
    # Month navigation header
    previous_col, month_col, next_col = st.columns([1, 4, 1])

    with previous_col:
        st.markdown("### ‹")

    with month_col:
        st.markdown(
            f"<div style='text-align: center; font-weight: 600; padding-top: 18px;'>"
            f"{month_name} {year}"
            f"</div>",
            unsafe_allow_html=True
        )

    with next_col:
        st.markdown("### ›")

    month_calendar = calendar.monthcalendar(year, month)

    weekdays = ["M", "T", "W", "T", "F", "S", "S"]

    # Weekday headings
    columns = st.columns(7, gap="small")

    for column, day in zip(columns, weekdays):
        with column:
            st.caption(day)

    # Calendar dates
    for week_index, week in enumerate(month_calendar):

        columns = st.columns(7, gap="small")

        for column, day in zip(columns, week):

            with column:
                if day != 0:
                    st.write(f"**{day}**" if week_index == 1 else str(day))
                else:
                    st.write(" ")