
import streamlit as st
import pandas as pd

from components.monthly_calendar import render_monthly_calendar
from components.header import render_header


# Temporary employee vacation data
vacation_data = {
    "Employee": ["Employee 1", "Employee 2", "Employee 3", "Employee 4"],
    "Mon 7": ["", "6h + 2h OT", "", ""],
    "Tue 8": ["8h", "", "", ""],
    "Wed 9": ["", "", "4h", ""],
    "Thu 10": ["", "", "", "7h + 1h OT"],
    "Fri 11": ["", "", "", ""],
    "Sat 12": ["", "", "", ""],
    "Sun 13": ["", "", "", ""]
}


# Weekly employee rotation
morning_rotation = [
    ["Employee 1", "Employee 2", "Employee 3"],
    ["Employee 6", "Employee 1", "Employee 2"],
    ["Employee 5", "Employee 6", "Employee 1"],
    ["Employee 4", "Employee 5", "Employee 6"],
    ["Employee 3", "Employee 4", "Employee 5"],
    ["Employee 2", "Employee 3", "Employee 4"]
]

afternoon_rotation = [
    ["Employee 4", "Employee 5", "Employee 6"],
    ["Employee 3", "Employee 4", "Employee 5"],
    ["Employee 2", "Employee 3", "Employee 4"],
    ["Employee 1", "Employee 2", "Employee 3"],
    ["Employee 6", "Employee 1", "Employee 2"],
    ["Employee 5", "Employee 6", "Employee 1"]
]


# Fixed monitoring pattern by employee position
monitoring_pattern = {
    "Mon 7": [True, True, False],
    "Tue 8": [True, True, False],
    "Wed 9": [True, True, False],
    "Thu 10": [False, True, True],
    "Fri 11": [False, True, True]
}


# Temporary weekly on-call assignment
on_call_employee = "Employee 1"

# Individual daily coverage overrides
on_call_overrides = {
    "Thu 10": "Employee 3"
}


# Temporary monitoring data - Week 1
monitoring_data = {
    "Employee": [
        "ON-CALL",
        "MORNING SHIFT",
        "Employee 1",
        "Employee 2",
        "Employee 3",
        "AFTERNOON SHIFT",
        "Employee 4",
        "Employee 5",
        "Employee 6"
    ],
    "Mon 7": [
        on_call_overrides.get("Mon 7", on_call_employee),
        "",
        "●", "●", "", "", "●", "●", ""
    ],
    "Tue 8": [
        on_call_overrides.get("Tue 8", on_call_employee),
        "",
        "●", "●", "", "", "●", "●", ""
    ],
    "Wed 9": [
        on_call_overrides.get("Wed 9", on_call_employee),
        "",
        "●", "●", "", "", "●", "●", ""
    ],
    "Thu 10": [
        on_call_overrides.get("Thu 10", on_call_employee),
        "",
        "", "●", "●", "", "", "●", "●"
    ],
    "Fri 11": [
        on_call_overrides.get("Fri 11", on_call_employee),
        "",
        "", "●", "●", "", "", "●", "●"
    ],
    "Sat 12": [
        on_call_overrides.get("Sat 12", on_call_employee),
        "", "", "", "", "", "", "", ""
    ],
    "Sun 13": [
        on_call_overrides.get("Sun 13", on_call_employee),
        "", "", "", "", "", "", "", ""
    ]
}

# Vacation cell styling
def style_vacation_cell(value):

    if not value:
        return ""

    hours = 0

    parts = value.split("+")

    for part in parts:
        part = part.strip()

        if "h" in part:
            number = part.split("h")[0].strip()
            hours += int(number)

    if hours >= 8:
        return "background-color: #F6DADA"

    return "background-color: #FFF2CC"


def render_calendar():

    # Page header
    render_header(
        "Calendar",
        "Overview of team schedules and availability."
    )

    # Main layout
    main_column, side_column = st.columns([2.6, 1])

    # Main area: tables
    with main_column:

        # Week navigation header
        previous_col, week_col, next_col = st.columns([1, 4, 1])

        with previous_col:
            st.markdown("### ‹")

        with week_col:
            st.markdown(
                "<h3 style='text-align: center;'>"
                "Week 50 · December 2026"
                "</h3>",
                unsafe_allow_html=True
            )

        with next_col:
            st.markdown(
                "<h3 style='text-align: right;'>›</h3>",
                unsafe_allow_html=True
            )

        # Vacation schedule
        st.subheader("Vacation schedule")

        vacation_df = pd.DataFrame(vacation_data)

        styled_vacation_df = vacation_df.style.map(
            style_vacation_cell,
            subset=vacation_df.columns[1:]
        )

        st.dataframe(
            styled_vacation_df,
            hide_index=True,
            use_container_width=True
        )

        # Monitoring schedule
        st.subheader("Monitoring schedule")

        monitoring_df = pd.DataFrame(monitoring_data)

        styled_monitoring_df = (
            monitoring_df.style
            .map(
                lambda value: (
                    "background-color: #EAF0F5"
                    if value == "●"
                    else ""
                )
            )
            .format(
                lambda value: "" if value == "●" else value
            )
        )

        st.dataframe(
            styled_monitoring_df,
            hide_index=True,
            use_container_width=True
        )

    # Right panel: summary and legend
    with side_column:

        # Monthly calendar
        with st.container(border=True):
            render_monthly_calendar()

        # Summary
        with st.container(border=True):
            st.subheader("Summary")
            st.caption("Team overview")

            st.metric("Employees", 24)
            st.metric("On vacation", 3)

        # Legend
        with st.container(border=True):
            st.subheader("Legend")

            st.markdown("🟦 Vacation")
            st.markdown("🩵 Monitoring")
            st.markdown("⬜ No monitoring")
            st.markdown("⬛ Employee on vacation")