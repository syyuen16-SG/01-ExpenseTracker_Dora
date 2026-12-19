PERSONAL EXPENSE & CLAIM TRACKER
=================================

1. Open Command Prompt and switch on your existing Python 3.12 environment:
   Type exactly:
   activate
   Check that (venv_py312) appears at the start of the Command Prompt line.
   This must be the first step, before installing packages or running the app.
   The venv_py312 environment must remain outside the app folder.

2. Download expense_tracker.zip and save it directly in:
   C:\pythoncourse\apps\01-ExpenseTracker

3. In File Explorer, right-click expense_tracker.zip, choose Extract All,
   and extract the files into:
   C:\pythoncourse\apps\01-ExpenseTracker

4. In the already activated Command Prompt, go to the app folder:
   cd /d C:\pythoncourse\apps\01-ExpenseTracker

5. Install the packages inside the switched-on venv_py312 environment:
   python -m pip install -r requirements.txt

6. Run the app:
   python -m streamlit run app.py

7. Open the browser page shown by Streamlit (usually http://localhost:8501).

8. The first time the app runs, it automatically creates expenses.xlsx in:
   C:\pythoncourse\apps\01-ExpenseTracker
   The workbook starts with five sample Singapore expenses.

9. Add expenses on the left. On the right, edit cells, change the Claimed
   checkbox, delete rows using the table row menu, and click Save table changes.

IMPORTANT:
- Keep app.py, requirements.txt, and expenses.xlsx in:
  C:\pythoncourse\apps\01-ExpenseTracker
- The app creates expenses.xlsx automatically if it is missing.
- Do not put venv_py312 inside the app folder.
