[notes.md](https://github.com/user-attachments/files/35866408/notes.md)
# Day 86: Project 3 README + Streamlit Basics

## Quick Overview
- **Topic:** Finishing the Project 3 README, then my first two Streamlit apps: a hello world and a CSV explorer
- **What I learned:** A Streamlit app is a script that re-runs from the top on every click, and testing the boring edge cases (messy files) finds bugs that a happy-path test misses
- **Tools:** Python, Streamlit, pandas, matplotlib, Jupyter Notebook
- **Code:** `app_hello.py`, `app_csv_explorer.py`, `csv_explorer_helpers.py` (plain functions, tested in the notebook)
- **Data note:** the apps need no data file. The explorer takes any CSV you upload, and has a synthetic demo option. The Mall Customers file was used for testing only (not included)
- **Run with:** Streamlit 1.67, pandas 3.0, matplotlib 3.11 (`requirements.txt` asks for streamlit 1.40 or newer)

## Introduction
- Day 84 and 85 finished the analysis for Project 3. Day 86 packages it: a README that explains it, and a first look at turning Python into a small web tool
- `README.md` in this folder is the Project 3 README (the roadmap's task for today)
- Streamlit apps are not notebooks. They are `.py` files that you start with `streamlit run`
- The notebook in this folder does not build the apps. It tests the functions behind the explorer and runs both apps without a browser

## Definitions
- **Streamlit:** a Python library that turns a script into a web page
- **Widget:** a control such as a text box, slider, checkbox or file uploader. Calling it returns its current value
- **Re-run:** every time you touch a widget, Streamlit runs the whole script again from the top
- **`st.write`, `st.title`, `st.dataframe`, `st.metric`, `st.pyplot`:** functions that draw text, a heading, a table, a number card and a matplotlib chart
- **`st.file_uploader`:** gives you the uploaded file. `.getvalue()` returns its bytes
- **`@st.cache_data`:** remembers the result of a function so it does not run again on every re-run
- **`st.stop()`:** ends the script early. It is how the app waits for a file
- **AppTest:** Streamlit's tool for running an app from Python and clicking its widgets, without a browser
- **Regression test:** a test added after a bug, so the bug cannot come back

## Important Concepts
- **Hello world (`app_hello.py`)**
  - `st.title("Hello, Streamlit")`, `st.write(...)` for text and a dictionary, and `st.dataframe(...)` for the five Project 3 segments
  - A text box shows the re-run idea: type a name, press Enter, and the page says "Nice to meet you, ..."
- **CSV explorer (`app_csv_explorer.py`)**
  - Sidebar: a file uploader, and a box to use synthetic demo data (only used when no file is uploaded)
  - Page: row, column and missing-value counts, the first 20 rows, `df.describe()` for the numeric columns, a table of missing values, then a column picker, a bins slider and a histogram with the mean and the median
  - Friendly messages instead of crashes: an unreadable file shows a red error, a file with no numeric columns shows a warning, and a column with no values shows a warning
  - The file is read in memory and not saved by the app
- **Keeping the logic testable**
  - The functions that read and summarize a file live in `csv_explorer_helpers.py` with no Streamlit code in them, so a notebook can test them
- **Testing the reader on 12 messy files: 12 of 12 pass**
  - Comma, semicolon, tab and pipe separators, a one-column file, Latin-1 text, a comma inside quotes, a header-only file, a file with only text columns, an empty file, a file with only spaces, and rows of different length
  - **Testing found a real bug in my first version.** A one-column file (`a`, `1`, `2`, `3`) was read as two columns called `Unnamed: 0` and `Unnamed: 1`, because pandas' automatic separator guess was too eager. The fix: look only for `;`, tab and `|` with `csv.Sniffer`, and leave the file alone if none is found. The one-column case is now a regression test
- **Running the apps without a browser (AppTest)**
  - Hello world: no error, one title, one table, and typing a name changes the page text
  - Explorer: "Rows 200, Columns 5, Cells with missing values 6" on the demo data. I clicked all 4 columns with 5, 20 and 60 bins: 12 combinations, 0 crashes
  - AppTest cannot click the file uploader, so I checked the real upload separately: I started the app with `streamlit run`, uploaded the Mall Customers CSV in a headless browser and picked the Spending Score column. The numbers on the page matched my Day 84 notebook (mean 50.2, median 50, 200 rows, no missing values)
- **Practice: an ID column is not a measurement**
  - The strongest correlation in the Mall file looks like `CustomerID` with Annual Income (0.978). That is only because the customers are listed roughly by income
  - After skipping columns that look like an ID (whole numbers, all different, counting up by one), the strongest pair is Age and Spending (-0.327), the same link as on Day 84
- **Mini Challenge: numbers stored as text**
  - `"1,200"`, `"$950"` and `"12%"` are text to pandas. A small function that removes `,`, `$` and `%` and converts a column when at least 90% of its values parse turned `sales` and `growth` into numbers
  - The explorer does not do this yet
- **Privacy**
  - On my own computer an uploaded file stays on my computer. If an app is put online, uploaded files go to the server that runs it. This matters before Day 87

## Step-by-Step Explanation
- **Step 1:** Write the hello world script and run it with `streamlit run app_hello.py`
- **Step 2:** Move the reading and summary logic into plain functions (`csv_explorer_helpers.py`)
- **Step 3:** Build the explorer page in the order a user needs it: upload, preview, summary, missing values, histogram
- **Step 4:** Handle the bad cases with messages (`st.error`, `st.warning`, `st.stop`)
- **Step 5:** Test the functions on messy files in a notebook, and fix what breaks
- **Step 6:** Run the apps headlessly with AppTest and click every column and bin setting
- **Step 7:** Check the file upload in a real browser, which AppTest cannot do
- **Step 8:** Finish the README with the results, the pictures, the limits and how to run

## Examples
- **A page is a script:** `st.title`, then `st.write`, then `st.dataframe` draw in that order, top to bottom
- **A widget returns a value:** `name = st.text_input("Your name")` gives an empty string until someone types
- **A bad file:** an empty upload shows "Could not read this file: The file is empty." and the page stops, with no traceback

## Common Mistakes
- Forgetting that the whole script re-runs on every click (a slow step runs again and again unless it is cached)
- Not calling `plt.close(fig)` after `st.pyplot(fig)`, so figures pile up
- Testing only a clean file. The bug above was found by a one-column file
- Trusting pandas' separator guess on every file
- Putting the logic inside the Streamlit script, where a notebook cannot test it
- Treating an ID column as a measurement (correlation with CustomerID)
- Assuming an uploaded file is private after the app is put online
- Saying "tested" when only the happy path was tested

## Interview Questions
- How does a Streamlit app run? What happens when a user moves a slider?
- What does `@st.cache_data` do, and why is it needed?
- How would you test a Streamlit app without a browser?
- Why keep the logic in plain functions instead of inside the app script?
- What are the privacy risks of letting users upload files to a hosted app?
- How would you handle a CSV with an unknown separator or encoding?
- Why is correlating with an ID column misleading?

## Key Takeaways
- Streamlit turns a script into a page, and every widget click re-runs the script
- Keep the logic in plain functions, so you can test it
- Test with messy input: the edge cases are where the bugs are
- Bad input should get a message, not a traceback
- AppTest is good for clicking widgets. It cannot test a file upload, so check that in a browser
- When an app is online, uploaded files go to the server

## Limits (honest notes)
- The apps run on my computer only. Deploying is Day 87
- The histogram list includes ID columns such as `CustomerID`, and text-stored numbers such as `"1,200"` are not converted. The notebook shows how to fix both, but the app does not do it yet
- The reader only looks for `;`, tab and `|` as other separators, and for UTF-8 or Latin-1 text. Other encodings may show odd characters
- The preview shows only the first 20 rows, and a very large file would be slow to read
- 12 test files is a small set, not a guarantee
- The README claims only what the analysis supports: the business ideas are hypotheses, and the data has no sales or campaign results
- I cannot push to GitHub for you. Pushing the README and checking how it looks on GitHub is a step to do yourself

## Summary
- The Project 3 README is written: segments, PCA picture, how much to trust them, key insights as hypotheses, limits, and how to run
- Hello world app: `st.title`, `st.write`, `st.dataframe`, plus a text box that shows the re-run idea
- CSV explorer: upload, preview, `df.describe()`, missing values, and a histogram of any numeric column
- Testing the reader on 12 messy files found a one-column bug. It is fixed, and now a regression test
- Both apps ran cleanly without a browser, and the real upload worked in a headless browser with the Mall Customers file
- Next: Day 87, deploy a Streamlit app
