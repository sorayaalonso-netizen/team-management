import streamlit as st
import pandas as pd

from components.header import render_header


def render_administration():

    # Form visibility
    if "show_add_employee_form" not in st.session_state:
        st.session_state.show_add_employee_form = False
    if "show_add_employee_confirmation" not in st.session_state:
        st.session_state.show_add_employee_confirmation = False
    if "show_remove_employee_form" not in st.session_state:
        st.session_state.show_remove_employee_form = False
    if "show_remove_employee_confirmation" not in st.session_state:
        st.session_state.show_remove_employee_confirmation = False
    if "show_on_call_confirmation" not in st.session_state:
        st.session_state.show_on_call_confirmation = False
    if "show_rotation_confirmation" not in st.session_state:
        st.session_state.show_rotation_confirmation = False

    # Saved rotation settings
    if "saved_morning_employees" not in st.session_state:
        st.session_state.saved_morning_employees = 4
    if "saved_afternoon_employees" not in st.session_state:
        st.session_state.saved_afternoon_employees = 4

    # Page header
    render_header(
        "Administration",
        "Manage employees, vacation requests and team schedules."
    )

    # Overview
    st.subheader("Overview")

    employees_col, requests_col = st.columns(2)

    with employees_col:
        with st.container(border=True):
            st.caption("Employees")
            st.metric("Total employees", "12")

    with requests_col:
        with st.container(border=True):
            st.caption("Pending requests")
            st.metric("Vacation requests", "3")

    # Pending vacation requests
    st.divider()

    st.subheader("Pending vacation requests")

    requests_data = {
        "Employee": [
            "Employee 1",
            "Employee 3",
            "Employee 4"
        ],
        "Period": [
            "21–25 Dec 2026",
            "28 Dec 2026",
            "4–5 Jan 2027"
        ],
        "Regular": [
            "32 h",
            "8 h",
            "8 h"
        ],
        "OT": [
            "8 h",
            "0 h",
            "8 h"
        ],
        "Total": [
            "40 h",
            "8 h",
            "16 h"
        ],
        "Comment": [
            "Family trip",
            "—",
            "Personal"
        ]
    }

    requests_df = pd.DataFrame(requests_data)

    st.dataframe(
        requests_df,
        use_container_width=True,
        hide_index=True
    )

    # Employee management
    st.divider()

    st.subheader("Employee management")

    employees_data = {
        "Name": [
            "Employee 1",
            "Employee 2",
            "Employee 3",
            "Employee 4",
            "Employee 5",
            "Employee 6"
        ],
        "Email": [
            "employee1@example.com",
            "employee2@example.com",
            "employee3@example.com",
            "employee4@example.com",
            "employee5@example.com",
            "employee6@example.com"
        ],
        "Role": [
            "L1",
            "L2",
            "L1",
            "L3",
            "L2",
            "L1"
        ],
        "Rotation order": [
            1,
            2,
            3,
            4,
            5,
            6
        ]
    }

    employees_df = pd.DataFrame(employees_data)

    st.dataframe(
        employees_df,
        use_container_width=True,
        hide_index=True
    )

    # Employee management actions
    add_col, remove_col = st.columns(2)

    with add_col:
        if st.button("Add employee", use_container_width=True):
            st.session_state.show_add_employee_form = (
                not st.session_state.show_add_employee_form
            )

            st.session_state.show_remove_employee_form = False
            st.session_state.show_add_employee_confirmation = False

    with remove_col:
        if st.button("Remove employee", use_container_width=True):
            st.session_state.show_remove_employee_form = (
                not st.session_state.show_remove_employee_form
            )

            st.session_state.show_add_employee_form = False
            st.session_state.show_remove_employee_confirmation = False

    # Add employee form
    if st.session_state.show_add_employee_form:

        with st.container(border=True):

            st.subheader("Add a new employee")

            name = st.text_input("Full name")

            email = st.text_input("Email")
            st.caption("Only company email addresses ending in @company.com are allowed.")

            role = st.selectbox(
                "Role",
                ["L1", "L2", "L3"]
            )

            rotation_order = st.number_input(
                "Rotation order",
                min_value=1,
                step=1
            )

            if st.button(
                "Save employee",
                use_container_width=True
            ):
                st.session_state.show_add_employee_confirmation = True

    # Remove employee form
    if st.session_state.show_remove_employee_form:

        with st.container(border=True):

            st.subheader("Remove an employee")

            employee_to_remove = st.selectbox(
                "Select employee",
                employees_data["Name"]
            )

            if st.button(
                "Remove selected employee",
                use_container_width=True
            ):
                st.session_state.show_remove_employee_confirmation = True

    # Add employee confirmation dialog
    if st.session_state.show_add_employee_confirmation:

        @st.dialog("Confirm new employee")
        def confirm_add_employee():

            st.write("Are you sure you want to add this employee?")

            st.write(f"**Name:** {name}")
            st.write(f"**Email:** {email}")
            st.write(f"**Role:** {role}")
            st.write(f"**Rotation order:** {rotation_order}")

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                if st.button("Confirm", use_container_width=True):
                    st.success("Employee confirmed.")
                    st.session_state.show_add_employee_confirmation = False

            with cancel_col:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.show_add_employee_confirmation = False
                    st.rerun()

        confirm_add_employee()

    # Remove employee confirmation dialog
    if st.session_state.show_remove_employee_confirmation:

        @st.dialog("Confirm employee removal")
        def confirm_remove_employee():

            employee_index = employees_data["Name"].index(
                employee_to_remove
            )

            employee_email = employees_data["Email"][employee_index]
            employee_role = employees_data["Role"][employee_index]
            rotation_order = employees_data["Rotation order"][employee_index]

            st.write(
                "Are you sure you want to remove this employee?"
            )

            st.write(f"**Name:** {employee_to_remove}")
            st.write(f"**Email:** {employee_email}")
            st.write(f"**Role:** {employee_role}")
            st.write(f"**Rotation order:** {rotation_order}")

            st.warning(
                "The employee will be removed from the rotation."
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                if st.button("Confirm", use_container_width=True):
                    st.success("Employee removal confirmed.")
                    st.session_state.show_remove_employee_confirmation = False
                    st.session_state.show_remove_employee_form = False

            with cancel_col:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.show_remove_employee_confirmation = False
                    st.rerun()

        confirm_remove_employee()

    # Team settings
    st.divider()

    st.subheader("Team settings")

    rotation_col, on_call_col = st.columns(2)

    # Rotation settings
    with rotation_col:
        with st.container(border=True):

            st.subheader("Rotation settings")

            morning_col, afternoon_col = st.columns(2)

            with morning_col:
                morning_employees = st.number_input(
                    "Morning shift employees",
                    min_value=0,
                    value=st.session_state.saved_morning_employees,
                    step=1,
                    key="morning_employees"
                )

            with afternoon_col:
                afternoon_employees = st.number_input(
                    "Afternoon shift employees",
                    min_value=0,
                    value=st.session_state.saved_afternoon_employees,
                    step=1,
                    key="afternoon_employees"
                )

            # Detect changes
            has_changes = (
                morning_employees != st.session_state.saved_morning_employees
                or afternoon_employees != st.session_state.saved_afternoon_employees
            )

            if st.button(
                "Save changes",
                use_container_width=True,
                disabled=not has_changes,
                type="primary",
                key="save_rotation_changes"
            ):
                st.session_state.show_rotation_confirmation = True
            
        # Rotation settings confirmation
        if st.session_state.show_rotation_confirmation:

            @st.dialog("Confirm rotation settings")
            def confirm_rotation_settings():

                st.write(
                    "Please review the new shift distribution."
                )

                morning = st.session_state.morning_employees
                afternoon = st.session_state.afternoon_employees

                st.metric("Morning shift employees", morning)
                st.metric("Afternoon shift employees", afternoon)

                st.write(f"Total employees per week: {morning + afternoon}")

                confirm_col, cancel_col = st.columns(2)

                with confirm_col:
                    if st.button("Confirm", use_container_width=True):
                        st.session_state.saved_morning_employees = morning
                        st.session_state.saved_afternoon_employees = afternoon

                        st.session_state.show_rotation_confirmation = False

                        st.success("Rotation settings saved successfully.")
                        st.rerun()

                with cancel_col:
                    if st.button("Cancel", use_container_width=True):
                        st.session_state.show_rotation_confirmation = False
                        st.rerun()

            confirm_rotation_settings()

    # On-call settings

    # Initialize on-call participants
    if "on_call_participants" not in st.session_state:
        st.session_state.on_call_participants = {
            "Employee 1": True,
            "Employee 2": True,
            "Employee 3": True,
            "Employee 4": True,
            "Employee 5": False,
            "Employee 6": False
        }

    # Initialize on-call rotation order
    if "on_call_orders" not in st.session_state:
        st.session_state.on_call_orders = {
            "Employee 1": 1,
            "Employee 2": 2,
            "Employee 3": 3,
            "Employee 4": 4,
            "Employee 5": 5,
            "Employee 6": 6
        }

    # Saved on-call settings
    if "saved_on_call_participants" not in st.session_state:
        st.session_state.saved_on_call_participants = (
            st.session_state.on_call_participants.copy()
        )

    if "saved_on_call_orders" not in st.session_state:
        st.session_state.saved_on_call_orders = (
            st.session_state.on_call_orders.copy()
        )

    # On-call settings column
    with on_call_col:
        with st.container(border=True):

            st.subheader("On-call settings")

            employee_col, participate_col, order_col = st.columns([2, 1, 1])

            with employee_col:
                st.caption("Employee")

            with participate_col:
                st.caption("Participate")

            with order_col:
                st.caption("Rotation order")

            employees = list(st.session_state.on_call_participants.keys())

            for employee in employees:

                employee_col, participate_col, order_col = st.columns([2, 1, 1])

                with employee_col:
                    st.write(employee)

                with participate_col:
                    st.checkbox(
                        "Participate",
                        key=f"participate_{employee}",
                        value=st.session_state.on_call_participants[employee],
                        label_visibility="collapsed"
                    )

                    st.session_state.on_call_participants[employee] = (
                        st.session_state[f"participate_{employee}"]
                    )

                with order_col:
                    st.number_input(
                        "Rotation order",
                        min_value=1,
                        step=1,
                        key=f"order_{employee}",
                        value=st.session_state.on_call_orders[employee],
                        disabled=not st.session_state.on_call_participants[employee],
                        label_visibility="collapsed"
                    )

                    st.session_state.on_call_orders[employee] = (
                        st.session_state[f"order_{employee}"]
                    )

            # Detect changes
            has_on_call_changes = (
                st.session_state.on_call_participants
                != st.session_state.saved_on_call_participants
                or st.session_state.on_call_orders
                != st.session_state.saved_on_call_orders
            )

            if st.button(
                "Save changes",
                use_container_width=True,
                disabled=not has_on_call_changes,
                type="primary",
                key="save_on_call_changes"
            ):
                st.session_state.show_on_call_confirmation = True

    # On-call settings confirmation
    if st.session_state.show_on_call_confirmation:

        @st.dialog("Confirm on-call settings")
        def confirm_on_call_settings():

            st.write(
                "Please review the new on-call rotation settings."
            )

            st.subheader("Employees participating")

            selected_employees = [
                employee
                for employee in st.session_state.on_call_participants
                if st.session_state.on_call_participants[employee]
            ]

            selected_employees.sort(
                key=lambda employee: st.session_state.on_call_orders[employee]
            )

            for employee in selected_employees:
                order = st.session_state.on_call_orders[employee]
                st.write(f"**{order}.** {employee}")

            st.divider()

            st.write(
                f"Total participants: {len(selected_employees)}"
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                if st.button("Confirm", use_container_width=True):
                    st.session_state.saved_on_call_participants = (
                        st.session_state.on_call_participants.copy()
                    )

                    st.session_state.saved_on_call_orders = (
                        st.session_state.on_call_orders.copy()
                    )

                    st.session_state.show_on_call_confirmation = False

                    st.success("On-call settings saved successfully.")
                    st.rerun()

            with cancel_col:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.show_on_call_confirmation = False
                    st.rerun()

        confirm_on_call_settings()