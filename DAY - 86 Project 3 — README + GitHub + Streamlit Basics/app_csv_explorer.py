"""Day 86, part 2: a simple CSV explorer.  Run it with:  streamlit run app_csv_explorer.py

Upload a CSV, see a preview and df.describe(), then draw a histogram of one numeric column.
"""
import matplotlib.pyplot as plt
import streamlit as st

from csv_explorer_helpers import (describe_table, histogram_counts, make_demo_data,
                                  missing_table, numeric_columns, read_csv_bytes)

st.set_page_config(page_title="CSV explorer", page_icon="📊", layout="wide")
st.title("CSV explorer")
st.caption("Upload a CSV, look at its summary, and draw a histogram of one numeric column. "
           "The file is read in memory by the computer that runs this app. This app does not save it.")


@st.cache_data
def load(raw: bytes):
    return read_csv_bytes(raw)          # cached: the same file is not parsed again on every rerun


with st.sidebar:
    st.header("1. Data")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    use_demo = st.checkbox("Use synthetic demo data (used only if no file is uploaded)")

if uploaded is not None:
    try:
        df = load(uploaded.getvalue())
    except ValueError as err:
        st.error(f"Could not read this file: {err}")
        st.stop()
    source = uploaded.name
elif use_demo:
    df = make_demo_data()
    source = "synthetic demo data (not real customers)"
else:
    st.info("Upload a CSV in the sidebar, or tick the demo box to try the app.")
    st.stop()

st.subheader(f"Data: {source}")
col1, col2, col3 = st.columns(3)
col1.metric("Rows", f"{len(df):,}")
col2.metric("Columns", df.shape[1])
col3.metric("Cells with missing values", f"{int(df.isna().sum().sum()):,}")

st.subheader("Preview (first 20 rows)")
st.dataframe(df.head(20))

st.subheader("Summary of the numeric columns: df.describe()")
summary = describe_table(df)
if summary.empty:
    st.warning("This file has no numeric columns, so there is no summary and no histogram.")
    st.stop()
st.dataframe(summary)

missing = missing_table(df)
if missing.empty:
    st.success("No missing values.")
else:
    st.write("Columns with missing values:")
    st.dataframe(missing)

st.subheader("Histogram")
column = st.selectbox("Column", numeric_columns(df))
bins = st.slider("Number of bins", min_value=5, max_value=60, value=20)

try:
    counts, edges = histogram_counts(df[column], bins)
except ValueError as err:
    st.warning(str(err))
    st.stop()

values = df[column].dropna()
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(values, bins=bins, color="#0072B2", edgecolor="white")
ax.axvline(values.mean(), color="#D55E00", linestyle="--", label=f"mean {values.mean():.1f}")
ax.axvline(values.median(), color="#222222", linestyle=":", label=f"median {values.median():.1f}")
ax.set_xlabel(column)
ax.set_ylabel("Number of rows")
ax.set_title(f"{column} ({len(values):,} values, {len(df) - len(values):,} missing)")
ax.legend()
st.pyplot(fig)
plt.close(fig)                           # free the figure, because the script reruns on every click
