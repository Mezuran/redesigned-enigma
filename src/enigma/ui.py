import streamlit as st

st.title("Enigma Dashboard")
st.write("Welcome to the database interface.")

if st.button("Run System Check"):
    st.write("System is online!")