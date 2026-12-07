# 1. Imports
import streamlit as st
import pandas as pd
import numpy as np

# 2. Page configuration
st.set_page_config(
    page_title="My Streamlit App",
    page_icon="🚀",
    layout="wide"
)

# 3. Application header
st.title("My First Streamlit Application")
st.subheader("An interactive Python dashboard")
st.write("Welcome to my application!")

# 4. User inputs
name = st.text_input("Enter your name")
age = st.slider("Select your age", 18, 100, 25)

# 5. Data processing
data = pd.DataFrame({
    "Sales": np.random.randint(10, 100, 10)
})

# 6. Outputs and visualizations
st.header("Results")
st.metric("Total Sales", int(data["Sales"].sum()))
st.bar_chart(data)
st.dataframe(data)

# 7. Footer
st.divider()
st.caption("Developed with Streamlit")