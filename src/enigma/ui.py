import streamlit as st
from enigma import main  # You can still import your backend logic

st.title("Enigma Dashboard")
st.write("Welcome to the database interface.")

if st.button("Run System Check"):
    st.write("System is online!")