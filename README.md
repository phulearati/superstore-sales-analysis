# Superstore Sales Analysis

**Data Analysis Using Python, SQL and Statistics**
Final internship project by [Your Name]

An end-to-end sales analysis of the Kaggle Superstore dataset. Raw data is cleaned in Python, stored in MySQL, analysed with SQL queries and statistical tests, and presented in an interactive Streamlit dashboard.

## Highlights
- 9,799 sales records (after removing 1 duplicate), 2015 to 2018
- Total sales of about $2.26 million across 4,922 orders and 793 customers
- Technology earns the most revenue; Office Supplies has the most order lines but the lowest average sale
- Sales are right-skewed (mean about 230.76, median about 54.48)
- 114 high-value customers account for about 39% of total sales
- Sales peak towards the end of every year

## Tools Used
Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, SQLAlchemy, MySQL, MySQL Workbench, Streamlit, Plotly, VS Code

## Project Structure
- `data/train.csv`: raw dataset (Kaggle)
- `sql/schema.sql`: creates the database and table
- `sql/analysis_queries.sql`: 10 analysis queries
- `outputs/charts/`: 14 EDA charts
- `outputs/sql_results/`: query results as CSV
- `outputs/statistics_results.txt`: statistical test results
- `config.py`: database connection
- `01_load_clean.py`: cleans the data and loads it into MySQL
- `02_eda.py`: exploratory charts
- `03_sql_analysis.py`: runs the SQL queries from Python
- `04_statistics.py`: hypothesis tests
- `05_dashboard.py`: Streamlit dashboard
- `requirements.txt` and `.env.example`: setup files

## How to Run
1. Install Python 3.10+, MySQL Server and MySQL Workbench.
2. Clone the repo and open the folder.
3. Create a virtual environment and install the libraries:
   `python -m venv venv`, then `venv\Scripts\activate`, then `python -m pip install -r requirements.txt`
4. Run `sql/schema.sql` in MySQL Workbench.
5. Copy `.env.example` to `.env` and enter your MySQL password.
6. Run the scripts in order:
   ```
   python 01_load_clean.py
   python 02_eda.py
   python 03_sql_analysis.py
   python 04_statistics.py
   python -m streamlit run 05_dashboard.py
   ```
## Dataset
Superstore Sales dataset from Kaggle (`train.csv`).

## Author
Arati Phule