# Python for Analysis

## What I did
I used Python and pandas to analyse a year of weekly sales data for three
stores. First I loaded the CSV with `pd.read_csv` and checked it for problems:
a few missing values, duplicate rows, and store names written in different
cases like `CHENNAI` and `Chennai`. After cleaning that, I used `groupby` and
`pivot_table` to find which store, product and category earn the most revenue,
and drew charts with Seaborn. I did all of this step by step in a Jupyter
notebook so the code, results and my notes sit together. Then I moved the same
steps into `weekly_report.py`, so one command re-runs the whole analysis and
saves a new report and charts. That is the automation part of the lesson.

## Files
- `make_data.py`      - creates the sample (synthetic) data, `sales.csv`
- `analysis.ipynb`    - the notebook with code, results and notes (`analysis.html` is the same thing to read in a browser)
- `weekly_report.py`  - the automated weekly report script
- `charts/`           - charts made in the notebook
- `reports/`          - the report and charts the script saves for the latest week
- `screenshots/`      - outputs from the notebook and the script

## How to run
    pip install pandas matplotlib seaborn tabulate
    python make_data.py
    python weekly_report.py          # creates reports/<latest week>/
    jupyter notebook analysis.ipynb  # to open the notebook

To run it every Monday at 8:00 (Mac/Linux cron):

    0 8 * * 1  cd /path/to/python-for-analysis && python weekly_report.py

## What I learned
- Always inspect the data before analysing it. If I had not checked for
  duplicates and mixed-case store names, my totals would have been wrong.
- `groupby` is good for one summary at a time, like revenue per store.
  `pivot_table` is better when I want two dimensions side by side, like store
  by category.
- A notebook is great for exploring and explaining, because I can see each
  result right under the code that made it. A script is better for repeating
  the work, because it runs from one command.
- Averages and totals can hide things. Laptops sell the fewest units but earn
  the most revenue, so I need to look at units and revenue separately.
- Monthly numbers can be bumpy when a few expensive sales swing the totals,
  so I should be careful about saying revenue "rises steadily".
- Writing the conclusions with code (f-strings) means the numbers update
  themselves when the data changes, so the notes never go out of date.
