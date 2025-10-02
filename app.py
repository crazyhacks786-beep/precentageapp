import streamlit as st

st.title("📊 Percentage Calculator")

# User input
obtained = st.number_input("Enter Obtained Marks", min_value=0)
total = st.number_input("Enter Total Marks", min_value=1)

# Calculation
if total > 0:
    percentage = (obtained / total) * 100
    st.write(f"✅ Your Percentage: {percentage:.2f}%")##
