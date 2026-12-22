# CS3610 Lab 8: Structural design patterns
# Streamlit front end for the four tasks. The pattern code stays in the task files.

import sys
from pathlib import Path

import streamlit as st

# Make the task files importable from any working directory
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from task1_adapter import (
    TaxCalculator, AccountingModule, CreditAuthorizationService,
    ForecastingModule, create_sources
)
from task2_bridge import PayrollApp, SalariedEmployee, HourlyEmployee, Contractor
from task3_composite import create_company
from task4_facade import TicketPurchaseFactory, EventCheckInFactory


st.set_page_config(page_title="CS3610 Lab 8: Structural patterns")
st.title("Lab 8: Structural design patterns")
st.caption("Adapter, Bridge, Composite and Facade, each running the lab's own classes.")

tab1, tab2, tab3, tab4 = st.tabs(["Adapter", "Bridge", "Composite", "Facade"])


# Task 1: three services, three formats, one JSON interface
with tab1:
    raw_outputs = {
        "Tax calculator": ("CSV", TaxCalculator().export_csv()),
        "Accounting module": ("XML", AccountingModule().export_xml()),
        "Credit authorization": ("JSON", CreditAuthorizationService().get_authorization())
    }

    source_name = st.selectbox("Pick a financial service", list(raw_outputs.keys()))
    raw_format, raw_text = raw_outputs[source_name]

    left, right = st.columns(2)

    with left:
        st.subheader(f"What the service returns ({raw_format})")
        st.code(raw_text)

    with right:
        st.subheader("What forecasting receives")
        source = create_sources()[source_name]
        st.json(ForecastingModule().collect(source))

    st.info("Each adapter wraps one service and exposes get_json(), the interface forecasting expects.")


# Task 2: any employee type can be paired with any payment method
with tab2:
    payroll = PayrollApp()

    employee_type = st.radio("Employee type", ["Salaried", "Hourly", "Contractor"], horizontal=True)
    name = st.text_input("Name", value="Ari")
    method = st.selectbox("Payment method", list(payroll.available_payment_methods.keys()))

    processor = payroll.get_processor(method)

    if employee_type == "Salaried":
        salary = st.number_input("Monthly salary ($)", min_value=0.0, value=4000.0, step=100.0)
        employee = SalariedEmployee(name, processor, salary)

    elif employee_type == "Hourly":
        hours = st.number_input("Hours worked", min_value=0.0, value=20.0, step=1.0)
        rate = st.number_input("Hourly rate ($)", min_value=0.0, value=25.0, step=1.0)
        employee = HourlyEmployee(name, processor, hours, rate)

    else:
        amounts_text = st.text_input("Deliverable amounts ($, comma separated)", value="300, 450")
        amounts = []

        for part in amounts_text.split(","):
            part = part.strip()
            if part != "":
                try:
                    amounts.append(float(part))
                except ValueError:
                    st.error(f"'{part}' is not a number.")

        employee = Contractor(name, processor, amounts)

    if st.button("Process payment"):
        st.success(employee.ProcessPayment())

    st.info("The employee classes calculate pay. The processor they hold pays it. Either side can change on its own.")


# Task 3: employees and departments answer the same two questions
with tab3:
    nodes = create_company()

    st.text(
        "Company\n"
        "├── IT Department\n"
        "│   ├── Support Team\n"
        "│   │   └── Nia ($50,000)\n"
        "│   └── Alex ($60,000)\n"
        "└── Robin ($65,000)"
    )

    node_name = st.selectbox("Pick a department or employee", list(nodes.keys()))
    task = st.text_input("Task to assign", value="Review the weekly report")

    node = nodes[node_name]

    st.metric("Total salary", f"${node.getTotalSalary():,.2f}")

    st.subheader("Assignments")
    for assignment in node.doOperation(task):
        st.write(f"- {assignment}")


# Task 4: two facades share one set of ticket records
with tab4:
    # Keep the records and both facades for the whole browser session
    if "ticket_records" not in st.session_state:
        st.session_state.ticket_records = {}
        st.session_state.purchase_service = TicketPurchaseFactory().create_facade(st.session_state.ticket_records)
        st.session_state.check_in_service = EventCheckInFactory().create_facade(st.session_state.ticket_records)

    left, right = st.columns(2)

    with left:
        st.subheader("Purchase a ticket")
        event = st.selectbox("Event", ["Concert ($35)", "Workshop ($20)"])
        customer = st.text_input("Customer name")

        if st.button("Buy ticket"):
            try:
                event_name = event.split(" (")[0]
                result = st.session_state.purchase_service.purchase_ticket(event_name, customer)
                st.success(result.replace("\n", "  \n"))
            except ValueError as error:
                st.error(str(error))

    with right:
        st.subheader("Check in")
        ticket_id = st.text_input("Ticket ID", placeholder="T001")

        if st.button("Check in"):
            try:
                st.success(st.session_state.check_in_service.check_in(ticket_id))
            except ValueError as error:
                st.error(str(error))

    st.subheader("Tickets this session")
    records = st.session_state.ticket_records

    if len(records) == 0:
        st.write("No tickets yet. Each event has five tickets.")
    else:
        rows = []
        for ticket_id, ticket in records.items():
            rows.append({
                "Ticket ID": ticket_id,
                "Event": ticket["event"],
                "Customer": ticket["customer"],
                "Checked in": "Yes" if ticket["checked_in"] else "No"
            })
        st.dataframe(rows, hide_index=True)
