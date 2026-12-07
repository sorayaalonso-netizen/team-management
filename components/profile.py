
import streamlit as st

from components.header import render_header


def render_profile():

    if "show_holidays_form" not in st.session_state:
        st.session_state.show_holidays_form = False
    if "show_overtime_form" not in st.session_state:
        st.session_state.show_overtime_form = False
    if "show_overtime_confirmation" not in st.session_state:
        st.session_state.show_overtime_confirmation = False
    if "overtime_confirmation_message" not in st.session_state:
        st.session_state.overtime_confirmation_message = ""
    if "show_shift_change_form" not in st.session_state:
        st.session_state.show_shift_change_form = False

    # Page header
    render_header(
        "My Profile",
        "Your personal information and team overview."
    )

    # Personal information
    with st.container(border=True):

        st.subheader("Personal information")

        name_col, email_col, position_col = st.columns(3)

        with name_col:
            st.caption("Full name")
            st.write("Employee Name")

        with email_col:
            st.caption("Email")
            st.write("employee@example.com")

        with position_col:
            st.caption("Position")
            st.write("SOC Analyst")
        st.divider()

        st.subheader("Notifications")

        # Dummy notifications
        st.markdown(
            '<span class="notification-badge approved">Approved</span> '
            'Holiday request: 21–25 December 2026',
            unsafe_allow_html=True
        )

        st.markdown(
            '<span class="notification-badge rejected">Rejected</span> '
            'Shift change request: 14 December 2026',
            unsafe_allow_html=True
        )
                
    # Personal overview
    st.subheader("Personal overview")

    # First row
    monitoring_col, holidays_col = st.columns(2)

    with monitoring_col:
        with st.container(border=True):

            st.subheader("Monitoring shifts")

            st.caption("Current week")
            st.write("Morning shift")
            st.caption("Monitoring days")
            st.write("Monday · Tuesday · Thursday")

            st.divider()

            st.caption("Next week")
            st.write("Afternoon shift")
            st.caption("Monitoring days")
            st.write("Monday · Wednesday · Friday")

    with holidays_col:
        with st.container(border=True):

            st.subheader("Remaining holidays")

            st.caption("Regular vacation hours")
            st.metric("Available", "80 h")

            st.divider()

            st.caption("Overtime vacation hours")
            st.metric("Available", "12 h")

    # Second row
    upcoming_col, on_call_col = st.columns(2)

    with upcoming_col:
        with st.container(border=True):

            st.subheader("Upcoming holidays")

            st.success("Approved")

            st.write("21–25 December 2026")

            st.metric("Total hours used", "40 h")

            st.caption("Next approved vacation")

    with on_call_col:
        with st.container(border=True):

            st.subheader("On-call duties")

            st.caption("Previous on-call")
            st.write("24-30 November 2026")

            st.divider()

            st.caption("Next on-call")
            st.write("14-20 December 2026")


    # Requests
    st.subheader("Requests")

    holidays_col, overtime_col, shift_col = st.columns(3)

    with holidays_col:
        with st.container(border=True):
            st.subheader("Request holidays")
            st.caption("Submit a vacation request to Administration.")

            if st.button(
                "Request holidays",
                key="request_holidays",
                use_container_width=True
            ):
                st.session_state.show_holidays_form = (
                    not st.session_state.show_holidays_form
                )

    with overtime_col:
        with st.container(border=True):
            st.subheader("Add overtime")
            st.caption("Register additional hours worked.")

            if st.button(
                "Add overtime",
                key="add_overtime",
                use_container_width=True
            ):
                st.session_state.show_overtime_form = (
                    not st.session_state.show_overtime_form
                )

    with shift_col:
        with st.container(border=True):
            st.subheader("Request shift change")
            st.caption("Propose a shift exchange with another employee.")

            if st.button(
                "Request shift change",
                key="request_shift_change",
                use_container_width=True
            ):
                st.session_state.show_shift_change_form = (
                    not st.session_state.show_shift_change_form
                )

    # Add overtime form
    if st.session_state.show_overtime_form:
        with st.container(border=True):

            st.subheader("Add overtime")

            st.caption(
                "Register additional hours worked and select the applicable multiplier."
            )

            overtime_col1, overtime_col2 = st.columns(2)

            with overtime_col1:
                st.number_input(
                    "Hours worked",
                    min_value=0.0,
                    step=0.5,
                    key="overtime_hours_worked"
                )

            with overtime_col2:
                st.selectbox(
                    "Overtime multiplier",
                    ["x150", "x175", "x200"],
                    key="overtime_multiplier"
                )

            # Calculate overtime vacation hours
            multiplier_values = {
                "x150": 1.5,
                "x175": 1.75,
                "x200": 2.0
            }

            worked_hours = st.session_state.overtime_hours_worked
            multiplier = multiplier_values[
                st.session_state.overtime_multiplier
            ]

            calculated_hours = worked_hours * multiplier

            st.metric(
                "OT vacation hours to add",
                f"{calculated_hours:.2f} h"
            )

            if st.button(
                "Add to OT balance",
                key="submit_overtime",
                use_container_width=True
            ):

                if worked_hours <= 0:
                    st.error(
                        "You must enter more than zero hours worked."
                    )

                else:
                    st.session_state.show_overtime_confirmation = True

            # Overtime confirmation dialog
            if st.session_state.show_overtime_confirmation:

                @st.dialog("Confirm overtime")
                def confirm_overtime():

                    st.write("Please review the overtime details:")

                    st.write(
                        f"**Hours worked:** {worked_hours} h"
                    )

                    st.write(
                        f"**Multiplier:** {st.session_state.overtime_multiplier}"
                    )

                    st.metric(
                        "OT vacation hours to add",
                        f"{calculated_hours:.2f} h"
                    )

                    st.write(
                        "Do you want to add these hours to your OT balance?"
                    )

                    confirm_col, cancel_col = st.columns(2)

                    with confirm_col:
                        if st.button(
                            "Confirm",
                            key="confirm_overtime",
                            use_container_width=True
                        ):
                            st.session_state.show_overtime_confirmation = False
                            st.session_state.overtime_confirmation_message = (
                                f"{calculated_hours:.2f} OT vacation hours "
                                "confirmed."
                            )
                            st.rerun()

                    with cancel_col:
                        if st.button(
                            "Cancel",
                            key="cancel_overtime",
                            use_container_width=True
                        ):
                            st.session_state.show_overtime_confirmation = False
                            st.rerun()

                confirm_overtime()

            if st.session_state.overtime_confirmation_message:

                st.success(
                    st.session_state.overtime_confirmation_message
                )

                if st.button(
                    "Dismiss",
                    key="dismiss_overtime_confirmation"
                ):
                    st.session_state.overtime_confirmation_message = ""
                    st.rerun()

    # Request holidays form
    if st.session_state.show_holidays_form:
        with st.container(border=True):

            st.subheader("Request holidays")

            st.caption(
                "Select the period and distribute the requested hours "
                "between regular vacation and overtime."
            )

            # Vacation period
            date_col1, date_col2 = st.columns(2)

            with date_col1:
                st.date_input(
                    "Start date",
                    key="holiday_start_date"
                )

            with date_col2:
                st.date_input(
                    "End date",
                    key="holiday_end_date"
                )

            st.divider()

            # Vacation hours
            hours_col1, hours_col2 = st.columns(2)

            with hours_col1:
                st.number_input(
                    "Regular vacation hours",
                    min_value=0.0,
                    step=1.0,
                    key="regular_vacation_hours"
                )

            with hours_col2:
                st.number_input(
                    "OT vacation hours",
                    min_value=0.0,
                    step=1.0,
                    key="ot_vacation_hours"
                )

            st.text_area(
                "Comment (optional)",
                key="holiday_comment"
            )

            if st.button(
                "Submit request",
                key="submit_holiday_request",
                use_container_width=True
            ):

                start_date = st.session_state.holiday_start_date
                end_date = st.session_state.holiday_end_date

                regular_hours = st.session_state.regular_vacation_hours
                ot_hours = st.session_state.ot_vacation_hours

                if end_date < start_date:
                    st.error(
                        "The end date cannot be earlier than the start date."
                    )

                elif regular_hours + ot_hours <= 0:
                    st.error(
                        "You must request at least one hour of vacation."
                    )

                else:
                    st.success(
                        "The form is complete and ready to submit."
                    )

    # Request shift change form
    if st.session_state.show_shift_change_form:
        with st.container(border=True):

            st.subheader("Request shift change")

            st.caption(
                "Select the employee and the date of the shift you want to exchange."
            )

            employee_col, date_col = st.columns(2)

            with employee_col:
                st.selectbox(
                    "Employee",
                    [
                        "Employee 2",
                        "Employee 3",
                        "Employee 4",
                        "Employee 5",
                        "Employee 6"
                    ],
                    key="shift_change_employee"
                )

            with date_col:
                st.date_input(
                    "Shift date",
                    key="shift_change_date"
                )

            st.button(
                "Send request",
                key="submit_shift_change",
                use_container_width=True
            )