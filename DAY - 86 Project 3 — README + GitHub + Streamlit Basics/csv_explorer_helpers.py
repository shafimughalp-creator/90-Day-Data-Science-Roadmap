"""Plain functions behind the CSV explorer. There is no Streamlit in this file, so they can be tested in a notebook."""
import csv
import io

import numpy as np
import pandas as pd


def read_csv_bytes(raw: bytes) -> pd.DataFrame:
    """Read the bytes of an uploaded CSV.

    Tries UTF-8 first, then Latin-1. If the comma split gives one column, it looks for a ; tab or | separator.
    Raises ValueError with a plain message when the file cannot be used.
    """
    if not raw or not raw.strip():
        raise ValueError("The file is empty.")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")          # Latin-1 accepts any byte, so this always works
    try:
        df = pd.read_csv(io.StringIO(text))
        if df.shape[1] == 1:                  # maybe the separator is not a comma. Check only the usual ones
            try:
                found = csv.Sniffer().sniff(text[:5000], delimiters=";\t|").delimiter
                guessed = pd.read_csv(io.StringIO(text), sep=found)
                if guessed.shape[1] > 1:
                    df = guessed
            except csv.Error:                 # no separator found: it really is a one-column file
                pass
    except pd.errors.EmptyDataError:
        raise ValueError("The file has no columns to read.")
    except pd.errors.ParserError as err:
        raise ValueError(f"The file does not look like a CSV ({err}).")
    if df.shape[1] == 0:
        raise ValueError("The file has no columns to read.")
    return df


def numeric_columns(df: pd.DataFrame) -> list:
    """Names of the columns that hold numbers (True/False columns are not counted)."""
    return df.select_dtypes(include="number").columns.tolist()


def describe_table(df: pd.DataFrame) -> pd.DataFrame:
    """df.describe() for the numeric columns, rounded to 2 decimals. Empty if there are none."""
    cols = numeric_columns(df)
    if not cols:
        return pd.DataFrame()
    return df[cols].describe().round(2)


def missing_table(df: pd.DataFrame) -> pd.DataFrame:
    """Columns that have missing values: how many and what share of the rows. Empty if nothing is missing."""
    counts = df.isna().sum()
    counts = counts[counts > 0]
    return pd.DataFrame({"missing": counts, "share of rows (%)": (100 * counts / len(df)).round(1)})


def histogram_counts(series: pd.Series, bins: int = 20):
    """Counts and bin edges for a histogram. Missing values are ignored. Raises ValueError if nothing is left."""
    clean = series.dropna()
    if clean.empty:
        raise ValueError("This column has no values to plot.")
    counts, edges = np.histogram(clean, bins=bins)
    return counts, edges


def make_demo_data(n: int = 200, seed: int = 42) -> pd.DataFrame:
    """Synthetic customers for trying the app. NOT the Mall Customers data. A few Income values are missing on purpose."""
    rng = np.random.default_rng(seed)
    age = rng.integers(18, 71, n)
    income = rng.normal(60, 25, n).clip(15, 140).round(0)
    spending = (80 - 0.6 * (age - 18) + rng.normal(0, 18, n)).clip(1, 100).round(0)
    df = pd.DataFrame({
        "CustomerID": np.arange(1, n + 1),
        "Gender": rng.choice(["Female", "Male"], n),
        "Age": age,
        "Income": income,
        "Spending": spending,
    })
    df.loc[rng.choice(n, 6, replace=False), "Income"] = np.nan
    return df
