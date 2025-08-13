# app.py
from sqlalchemy import create_engine, text
import streamlit as st
import pandas as pd

# Initialize engine for SQLite database (zomato.db)
engine = create_engine('sqlite:///zomato.db')

st.title("Zomato Food Delivery - Customer Management")

# Input fields for adding a customer
name = st.text_input("Customer Name")
email = st.text_input("Customer Email")

if st.button("Add Customer"):
    if name.strip() == "" or email.strip() == "":
        st.error("Please enter both name and email.")
    else:
        try:
            with engine.connect() as conn:
                conn.execute(
                    text("INSERT INTO customers (name, email) VALUES (:name, :email)"),
                    {"name": name, "email": email}
                )
                conn.commit()
            st.success(f"Customer '{name}' added successfully!")
        except Exception as e:
            st.error(f"Error adding customer: {e}")

if st.button("Show Customers"):
    try:
        query = "SELECT * FROM customers"
        with engine.connect() as conn:
            df = pd.read_sql(query, conn)
        if df.empty:
            st.info("No customers found.")
        else:
            st.dataframe(df)
    except Exception as e:
        st.error(f"Error fetching customers: {e}")
