# 💸 Personal Finance Expense Analyzer

A Streamlit application that helps users analyze personal expenses from CSV files.

The app automatically:

- Categorizes expenses
- Calculates total spending
- Shows spending by category
- Visualizes monthly trends
- Identifies top merchants
- Allows export of analyzed data

---

## Features

✅ Upload CSV expense files

✅ Automatic expense categorization

✅ Total, average, and highest expense metrics

✅ Spending by category chart

✅ Monthly spending trend analysis

✅ Top merchants breakdown

✅ Download cleaned and analyzed data

---

## Screenshot


### Uploaded Data and KPIs
![Uploaded Data](screenshots/01-uploaded-data.png)

### Expense Charts
![Dashboard Charts](screenshots/02-dashboard-charts.png)

### Download Results
![Download Results](screenshots/03-download-results.png)
---

## Sample CSV Format

```csv
Date,Description,Amount
2026-01-02,REWE Grocery Store,45.20
2026-01-04,Netflix Subscription,12.99
2026-01-05,DB Train Ticket,29.90
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/personal-finance-expense-analyzer.git
```

Move into the project directory:

```bash
cd personal-finance-expense-analyzer
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib

---

## Project Structure

```text
personal-finance-expense-analyzer/
│
├── app.py
├── requirements.txt
├── sample_expenses.csv
├── README.md
└── screenshots/
    └── dashboard.png
```

---

## Future Improvements

- AI-based expense categorization
- Budget tracking
- Savings prediction
- PDF bank statement support
- Interactive Plotly dashboards

---

## Author

Siddharth Shetty

M.Sc. Artificial Intelligence | BTU Cottbus-Senftenberg