# CS3610 Lab 7: Creational design patterns
# Streamlit front end for the three tasks. The pattern code stays in the task files.

import sys
from pathlib import Path

import streamlit as st

# Make the task files importable from any working directory
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from task1_zoo import TorontoZoo, CalgaryZoo
from task2_food import VegetarianFactory, NonVegetarianFactory
from task3_customer import WebAppBuilder, MobileAppBuilder, Director, REQUIRED_FIELDS


st.set_page_config(page_title="CS3610 Lab 7: Creational patterns")
st.title("Lab 7: Creational design patterns")
st.caption("Factory Method, Abstract Factory and Builder, each running the lab's own classes.")

tab1, tab2, tab3 = st.tabs(["Zoo tour (Factory Method)", "Food menus (Abstract Factory)", "Customer form (Builder)"])


# Task 1: each zoo decides which animals the shared tour creates
with tab1:
    zoos = {"Toronto Zoo": TorontoZoo(), "Calgary Zoo": CalgaryZoo()}
    zoo_name = st.radio("Pick a zoo", list(zoos.keys()), horizontal=True)

    lines = zoos[zoo_name].tour()

    # The first line is the itinerary, the rest are the animals
    st.subheader("Itinerary")
    st.text(lines[0])

    st.subheader("Animals on the tour")
    for line in lines[1:]:
        st.write(f"- {line}")

    st.info("Zoo.tour() is shared. Each zoo overrides create_animals(), the factory method.")


# Task 2: one factory per product family
with tab2:
    factories = {"Vegetarian": VegetarianFactory(), "Non-vegetarian": NonVegetarianFactory()}
    family = st.radio("Pick a menu", list(factories.keys()), horizontal=True)

    st.subheader(f"{family} menu")
    for food in factories[family].create_menu():
        st.write(f"- {food.get_name()}")

    st.info("Both factories create a burger, pizza and noodles. Only the non-vegetarian factory adds a cutlet.")


# Task 3: the director builds a customer with the chosen builder
with tab3:
    form_type = st.radio("Pick a form", ["Web form (7 fields)", "Mobile form (4 fields)"], horizontal=True)

    if form_type.startswith("Web"):
        builder = WebAppBuilder()
    else:
        builder = MobileAppBuilder()

    with st.form("customer_form"):
        values = {}

        for field, label in builder.get_fields():
            if field in REQUIRED_FIELDS:
                label = f"{label} *"
            values[field] = st.text_input(label, key=f"{form_type}_{field}")

        submitted = st.form_submit_button("Create customer")

    if submitted:
        try:
            customer = Director().build_customer(builder, values)

            st.success("Customer created")
            for field, label in builder.get_fields():
                st.write(f"**{label}:** {getattr(customer, field)}")

        except ValueError as error:
            st.error(str(error))

    st.caption("* required")
