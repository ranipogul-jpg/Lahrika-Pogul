import streamlit as st
import pandas as pd

st.title("EDA Automation App")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.write("### Dataset Shape")
    st.write(df.shape)

    st.write("### Column Names")
    st.write(df.columns)

    st.write("### Data Types")
    st.write(df.dtypes)