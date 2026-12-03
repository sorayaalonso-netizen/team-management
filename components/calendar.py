import streamlit as st
import pandas as pd

from components.header import render_header


# Temporary employee vacation data
vacation_data = {
    "Employee": ["Employee 1", "Employee 2", "Employee 3", "Employee 4"],
    "Mon 7": ["", "8h + 2h OT", "", ""],
    "Tue 8": ["8h", "", "", ""],
    "Wed 9": ["", "", "4h", ""],
    "Thu 10": ["", "", "", "8h + 1h OT"],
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
    "Thursday": "Employee 3"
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
        "Employee 1",
        "",
        "●",
        "●",
        "",
        "",
        "●",
        "●",
        ""
    ],
    "Tue 8": [
        "Employee 1",
        "",
        "●",
        "●",
        "",
        "",
        "●",
        "●",
        ""
    ],
    "Wed 9": [
        "Employee 1",
        "",
        "●",
        "●",
        "",
        "",
        "●",
        "●",
        ""
    ],
    "Thu 10": [
        "Employee 1",
        "",
        "",
        "●",
        "●",
        "",
        "",
        "●",
        "●"
    ],
    "Fri 11": [
        "Employee 1",
        "",
        "",
        "●",
        "●",
        "",
        "",
        "●",
        "●"
    ],
    "Sat 12": [
        "Employee 1",
        "", "", "", "", "", "", "", ""
    ],
    "Sun 13": [
        "Employee 1",
        "", "", "", "", "", "", "", ""
    ]
}

def render_calendar():

    # Page header
    render_header(
        "Calendar",
        "Overview of team schedules and availability."
    )

    # Main layout
    main_column, side_column = st.columns([4, 1])

    # Main area: tables
    with main_column:

        st.subheader("Vacation schedule")

        st.dataframe(
            vacation_data,
            hide_index=True,
            use_container_width=True
        )
        st.subheader("Monitoring schedule")

        # Create monitoring DataFrame
        monitoring_df = pd.DataFrame(monitoring_data)

        # Apply monitoring cell background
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

        with st.container(border=True):
            st.subheader("Summary")
            st.caption("Team overview")

            st.metric("Employees", 24)
            st.metric("On vacation", 3)
            st.metric("Pending requests", 5)

        with st.container(border=True):
            st.subheader("Legend")

            st.markdown("🟦 Vacation")
            st.markdown("🩵 Monitoring")
            st.markdown("⬜ No monitoring")
            st.markdown("⬛ Employee on vacation")