# Import the tools used by this app.
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date
 
# Set the workbook name and the expense columns.
excel_file = Path("expenses.xlsx")
column_names = ["Date", "Description", "Category", "Amount (S$)", "Claimed"]
category_names = ["Food", "Transport", "Groceries", "Shopping", "Bills", "Healthcare", "Entertainment", "Other"]
 
# Set the page to use the full browser width.
st.set_page_config(page_title="Personal Expense & Claim Tracker", page_icon="🌿", layout="wide")
 
# Add a soft mint theme and make the main page area wider.
st.markdown("""
<style>
    .stApp { background-color: #f2faf5; }
    [data-testid="stHeader"] { background-color: #f2faf5; }
    [data-testid="stMainBlockContainer"] {
        max-width: 100%;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    div[data-testid="stForm"] {
        background-color: #e4f3e9;
        border: 1px solid #c8e4d1;
        border-radius: 12px;
        padding: 18px;
    }
    div[data-testid="stMetric"] {
        background-color: #e4f3e9;
        border: 1px solid #c8e4d1;
        padding: 14px;
        border-radius: 12px;
    }
    .stButton button, .stFormSubmitButton button {
        background-color: #b9dfc7;
        color: #173d2a;
        border: 1px solid #9bcdae;
    }
    h1, h2, h3 { color: #000000; }
</style>
""", unsafe_allow_html=True)
 
# Create five sample expenses if the Excel workbook does not exist.
if not excel_file.exists():
    sample_expenses = [
        [date(2026, 12, 15), "Chicken rice lunch", "Food", 6.50, False],
        [date(2026, 12, 15), "MRT and bus rides", "Transport", 3.20, True],
        [date(2026, 12, 16), "FairPrice groceries", "Groceries", 28.75, False],
        [date(2026, 12, 17), "Kopi and kaya toast", "Food", 4.80, True],
        [date(2026, 12, 18), "Pharmacy essentials", "Healthcare", 12.40, False]
    ]
    sample_table = pd.DataFrame(sample_expenses, columns=column_names)
    sample_table.to_excel(excel_file, index=False)
 
# Read the saved expenses from the Excel workbook.
expenses_table = pd.read_excel(excel_file)
expenses_table["Date"] = pd.to_datetime(expenses_table["Date"]).dt.date
expenses_table["Claimed"] = expenses_table["Claimed"].fillna(False).astype(bool)
 
# Show the app title and a short instruction.
st.title("🌿 Personal Expense & Claim Tracker")
st.caption("Record everyday spending, keep track of claims, and save everything in expenses.xlsx.")
 
# Divide the page into an expense form and an overview with the expense table.
left_column, right_column = st.columns([0.36, 0.64], gap="large")
 
# Let the user enter a new expense on the left.
with left_column:
    st.subheader("Add a new expense")
    with st.form("new_expense_form", clear_on_submit=True):
        new_expense_date = st.date_input("Date", value=date.today())
        new_expense_description = st.text_input("Description", placeholder="e.g. Lunch at hawker centre")
        new_expense_category = st.selectbox("Category", category_names)
        new_expense_amount = st.number_input("Amount (S$)", min_value=0.01, step=0.10, format="%.2f")
        new_expense_claimed = st.checkbox("Already claimed")
        add_expense_button = st.form_submit_button("Add expense", use_container_width=True)
 
    # Check the form and add a valid expense to the workbook.
    if add_expense_button:
        if new_expense_description.strip() == "":
            st.error("Please enter a description.")
        else:
            new_expense_row = pd.DataFrame(
                [[new_expense_date, new_expense_description.strip(), new_expense_category, new_expense_amount, new_expense_claimed]],
                columns=column_names
            )
            expenses_table = pd.concat([expenses_table, new_expense_row], ignore_index=True)
            expenses_table.to_excel(excel_file, index=False)
            st.success("Expense added and saved.")
            st.rerun()
 
# Show the totals and the editable expense table on the right.
with right_column:
    st.subheader("Spending summary")
    total_spent = expenses_table["Amount (S$)"].sum()
    st.metric("Total Spent", f"S$ {total_spent:,.2f}")
 
    # Calculate and display the total for each category.
    st.markdown("**Total by Category**")
    if len(expenses_table) == 0:
        st.info("There are no expenses yet.")
    else:
        category_totals = expenses_table.groupby("Category")["Amount (S$)"].sum()
        for category_name, category_total in category_totals.items():
            st.write(f"{category_name}: S$ {category_total:,.2f}")
 
    st.divider()
    st.subheader("All expenses")
    st.caption("Edit any cell, tick or untick Claimed, or select rows on the left and use the delete button in the table toolbar.")
 
    # Let the user edit expenses and add or delete rows directly in the table.
    edited_expenses_table = st.data_editor(
        expenses_table,
        width="stretch",
        hide_index=True,
        num_rows="dynamic",
        key="expense_table_editor",
        column_config={
            "Date": st.column_config.DateColumn("Date", format="DD/MM/YYYY"),
            "Description": st.column_config.TextColumn("Description", required=True),
            "Category": st.column_config.SelectboxColumn("Category", options=category_names),
            "Amount (S$)": st.column_config.NumberColumn("Amount (S$)", min_value=0.01, format="S$ %.2f"),
            "Claimed": st.column_config.CheckboxColumn("Claimed")
        }
    )
 
    # Save table edits, claimed changes, and deleted rows to the Excel workbook.
    if not edited_expenses_table.equals(expenses_table):
        edited_expenses_table.to_excel(excel_file, index=False)
        st.success("Your changes have been saved to expenses.xlsx.")
 
# Show where the data is stored.
st.caption("Your data is stored in expenses.xlsx in the same folder as app.py.")
 