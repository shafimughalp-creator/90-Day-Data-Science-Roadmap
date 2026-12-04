"""Day 86, part 1: Streamlit hello world.  Run it with:  streamlit run app_hello.py"""
import pandas as pd
import streamlit as st

st.title("Hello, Streamlit")

st.write("This page is a normal Python script. Streamlit runs it from the top "
         "every time you touch a widget.")
st.write("`st.write` can show text, numbers, lists, dictionaries and tables:")
st.write({"project": "Customer segmentation", "segments": 5, "customers": 200})

# The five segments from Project 3 (averages from Day 85)
segments = pd.DataFrame({
    "segment": ["Older, low income, low spending", "Young trend spenders", "Affluent big spenders",
                "Affluent low spenders", "Mature middle"],
    "customers": [20, 54, 40, 39, 47],
    "age": [46.2, 25.2, 32.9, 39.9, 55.6],
    "income (k$)": [26.8, 41.1, 86.1, 86.1, 54.4],
    "spending score": [18.4, 62.2, 81.5, 19.4, 48.9],
})
st.dataframe(segments)

name = st.text_input("Your name")          # the script re-runs each time you type and press Enter
if name:
    st.write(f"Nice to meet you, {name}!")
