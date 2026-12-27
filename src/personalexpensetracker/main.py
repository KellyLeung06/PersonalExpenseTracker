import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

st.set_page_config(page_title="Finance Tracker", page_icon="💸", layout="wide")

def load_transactions(file):
    try:
        dataframe = pd.read_csv(file)
        st.write(dataframe)
        return dataframe
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        return None

def main():
    st.title("Finance Tracker")

    uploaded_file = st.file_uploader("Upload transaction CSV file", type=["csv"])

    if uploaded_file is not None:
        dataframe = load_transactions(uploaded_file)

main()