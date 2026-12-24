# 💰 Personal Expense Tracker with Data Visualization

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?logo=pandas)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-Interactive-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

> **A complete Python project for tracking, analysing, and visualising personal expenses — built as proof-of-work for Python Developer, Data Analyst, and Finance-related roles.**

---

## 📌 Problem Statement

Most people overspend without realising it. Without a structured way to track expenses, budgeting becomes guesswork. This project simulates a real-world personal finance tracker that:

- Records daily expenses across categories
- Identifies spending patterns and trends
- Visualises where your money goes
- Generates actionable financial insights

---

## 🏭 Industry Relevance

| Role | How This Project Helps |
|------|------------------------|
| **Python Developer** | Modular code, file I/O, data pipelines |
| **Data Analyst** | Pandas aggregation, groupby, trend analysis |
| **Business Analyst** | KPI dashboards, budget tracking, reporting |
| **Finance Analyst** | Category spend, monthly trends, payment analysis |
| **Automation Engineer** | Automated report + chart generation pipeline |

---

## ✨ Features

- ✅ **Synthetic Expense Dataset** — 6 months, 10+ categories, 5 payment methods
- ✅ **Data Cleaning Pipeline** — date parsing, deduplication, type validation
- ✅ **Category-wise Analysis** — total, percentage, avg per transaction
- ✅ **Monthly Trend Analysis** — spending over time with budget comparison
- ✅ **Payment Method Analysis** — UPI vs Cash vs Card breakdown
- ✅ **Daily Spending Trend** — with 7-day rolling average
- ✅ **Weekday Pattern Analysis** — which day do you spend the most?
- ✅ **Interactive Streamlit Dashboard** — filters, Plotly charts, download buttons
- ✅ **Auto-generated Reports** — .txt summary + CSV exports
- ✅ **Smart Insights** — auto-detected overspending alerts

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.9+** | Core language |
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Numerical operations |
| **Matplotlib** | Static chart generation |
| **Seaborn** | Styled statistical charts |
| **Plotly** | Interactive dashboard charts |
| **Streamlit** | Web dashboard framework |
| **CSV** | Data storage format |

---

## 📁 Folder Structure

```
Personal-Expense-Tracker-Visualization/
│
├── data/
│   └── expenses.csv              # Auto-generated 6-month expense dataset
│
├── src/
│   ├── generate_data.py          # Synthetic expense data generator
│   ├── analysis.py               # Data loading, cleaning & aggregation
│   ├── visualizations.py         # All chart generation functions
│   └── report.py                 # Report generator (TXT + CSV)
│
├── outputs/
│   ├── 01_category_bar.png
│   ├── 02_monthly_trend.png
│   ├── 03_payment_pie.png
│   ├── 04_daily_trend.png
│   ├── 05_weekday_bar.png
│   ├── 06_category_donut.png
│   └── 07_monthly_category_stack.png
│
├── reports/
│   ├── expense_report.txt
│   ├── category_summary.csv
│   ├── monthly_summary.csv
│   ├── payment_summary.csv
│   └── top_expenses.csv
│
├── docs/                         # Project documentation
├── images/                       # Screenshots for README
├── notebooks/                    # Jupyter notebooks (optional)
│
├── dashboard.py                  # 🎛️ Streamlit dashboard (main UI)
├── main.py                       # 🖥️ CLI pipeline runner
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/Personal-Expense-Tracker-Visualization.git
cd Personal-Expense-Tracker-Visualization
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run CLI Pipeline (generates data + charts + reports)
```bash
python main.py
```

### 5. Launch Interactive Dashboard
```bash
streamlit run dashboard.py
```
Open your browser at `http://localhost:8501`

---

## 📊 Sample Output

### Key Metrics (CLI Output)
```
📊 KEY METRICS
  total_spent              : ₹1,87,432.50
  total_transactions       : 892
  avg_daily_spending       : ₹1,029.80
  highest_category         : Rent
  most_used_payment        : UPI
```

### Charts Generated
| Chart | Description |
|-------|-------------|
| `01_category_bar.png` | Horizontal bar — total spend per category |
| `02_monthly_trend.png` | Line chart — monthly spending over 6 months |
| `03_payment_pie.png` | Pie — payment method distribution |
| `04_daily_trend.png` | Bar + rolling avg — daily spending |
| `05_weekday_bar.png` | Bar — avg spend per day of week |
| `06_category_donut.png` | Donut — category share |
| `07_monthly_category_stack.png` | Stacked bar — monthly × category |

---

## 🎓 Learning Outcomes

After completing this project you will understand:

- **Python file I/O** — reading/writing CSV files
- **Pandas** — `groupby`, `pivot_table`, `resample`, `rolling`
- **Data Cleaning** — handling nulls, type conversion, deduplication
- **Matplotlib/Seaborn** — production-quality static charts
- **Plotly** — interactive web charts
- **Streamlit** — building data dashboards
- **Modular Python** — separating logic into reusable modules
- **GitHub** — project documentation and version control

---

## 💼 Interview Talking Points

1. "I built a 6-month synthetic expense dataset with 10 categories and 5 payment methods."
2. "I created a full data pipeline: ingestion → cleaning → aggregation → visualisation → reporting."
3. "I built an interactive Streamlit dashboard with real-time filters, budget tracking, and download options."
4. "I modularised the code into separate files for data generation, analysis, visualisation, and reporting."
5. "I implemented a 7-day rolling average to smooth daily spending noise."

---

## 📅 Day-wise Proof Plan (GitHub Commits)

| Day | Task | Commit Message |
|-----|------|---------------|
| Day 1 | Setup + folder structure | `feat: initialise project structure and requirements` |
| Day 2 | Expense dataset creation | `feat: add synthetic expense data generator` |
| Day 3 | Data cleaning + analysis | `feat: add data cleaning and aggregation pipeline` |
| Day 4 | Static visualisations | `feat: add matplotlib/seaborn chart generation` |
| Day 5 | Streamlit dashboard | `feat: add interactive Streamlit dashboard with Plotly` |
| Day 6 | Reports + README | `docs: add report generator, README, and final outputs` |

---

## 🤝 Contributing

Pull requests welcome! For major changes, open an issue first.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👤 Author

**[Your Name]**
- GitHub: [@YOUR_USERNAME](https://github.com/seshu-8)
- LinkedIn: [Your LinkedIn](https://www.linkedin.com/in/seshu-babu-konijeti-74968b2b9?utm_source=share_via&utm_content=profile&utm_medium=member_android)

---

> ⭐ If this project helped you, please give it a star on GitHub!
