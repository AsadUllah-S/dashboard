import streamlit as st
from data import load_data

st.title("Analysis Dashboard")

df = load_data()
st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
st.dataframe(df)