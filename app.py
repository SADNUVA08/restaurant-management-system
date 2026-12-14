import logging

import mysql.connector
import streamlit as st

from customer_operations import (
    add_customer,
    delete_customer,
    get_all_customers,
    update_customer,
)

logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Restaurant Management System",
    page_icon="🍽️",
    layout="wide",
)

# Restaurant-style design
st.markdown(
    """
    <style>
    .stApp {
        background-color: #F5F5F5;
        color: #2C3E50;
    }

    h1 {
        color: #C0392B !important;
        text-align: center;
    }

    h2, h3 {
        color: #2C3E50 !important;
    }

    p, label {
        color: #2C3E50 !important;
    }

    [data-testid="stMetricLabel"] {
        color: #2C3E50 !important;
    }

    [data-testid="stMetricValue"] {
        color: #C0392B !important;
    }

    .stButton button,
    .stFormSubmitButton button {
        background-color: #E67E22;
        color: white !important;
        border-radius: 10px;
        border: none;
        font-weight: bold;
    }

    .stButton button:hover,
    .stFormSubmitButton button:hover {
        background-color: #D35400;
        color: white !important;
    }

    input {
        color: #2C3E50 !important;
        background-color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.title("🍽️ Restaurant Management System")

st.markdown(
    """
    ### Welcome

    Manage restaurant records efficiently through
    a simple and reliable management system.
    """
)

st.divider()

# Customer count
try:
    customers = get_all_customers()

except mysql.connector.Error:
    logger.exception("Loading customers failed")
    st.error("Could not load customer information.")
    customers = []

st.metric("Total Customers", len(customers))

st.divider()

# ADD CUSTOMER
st.subheader("Add New Customer")

with st.form("add_customer_form"):

    customer_name = st.text_input("Customer Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")

    add_submitted = st.form_submit_button(
        "Add Customer"
    )

if add_submitted:

    try:
        new_customer_id = add_customer(
            customer_name,
            email,
            phone,
        )

    except ValueError as error:
        st.error(str(error))

    except mysql.connector.Error:
        logger.exception("Adding customer failed")
        st.error(
            "Could not add customer. Please try again."
        )

    else:
        st.success(
            f"Customer added successfully! ID: {new_customer_id}"
        )

st.divider()

# UPDATE CUSTOMER
st.subheader("Update Customer")

with st.form("update_customer_form"):

    update_id = st.text_input(
        "Customer ID to Update"
    )

    update_name = st.text_input(
        "New Customer Name"
    )

    update_email = st.text_input(
        "New Email"
    )

    update_phone = st.text_input(
        "New Phone"
    )

    update_submitted = st.form_submit_button(
        "Update Customer"
    )

if update_submitted:

    try:
        updated = update_customer(
            update_id,
            update_name,
            update_email,
            update_phone,
        )

    except ValueError as error:
        st.error(str(error))

    except mysql.connector.Error:
        logger.exception("Updating customer failed")
        st.error(
            "Could not update customer. Please try again."
        )

    else:
        if updated:
            st.success(
                "Customer updated successfully."
            )
        else:
            st.warning(
                "Customer ID not found or no changes were made."
            )

st.divider()

# DELETE CUSTOMER
st.subheader("Customer Management")

delete_id = st.text_input(
    "Enter Customer ID to Delete"
)

if st.button("Delete Customer"):

    try:
        deleted = delete_customer(
            delete_id
        )

    except ValueError as error:
        st.error(str(error))

    except mysql.connector.Error:
        logger.exception("Deleting customer failed")
        st.error(
            "Could not delete customer. Please try again."
        )

    else:
        if deleted:
            st.success(
                "Customer deleted successfully."
            )
        else:
            st.warning(
                "Customer ID not found."
            )

st.divider()

st.info("Restaurant Customer Management Dashboard")