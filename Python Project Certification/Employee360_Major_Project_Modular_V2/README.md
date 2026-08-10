# Employee 360 - Modular Major Project

A modular CSV-based Employee Management, Search, Analytics and Reporting application.

## Run

```bash
pip install -r requirements.txt
python main.py
```

## Default login

- Username: `admin`
- Password: `1234`

## Project structure

```text
Employee360_Major_Project_Modular/
│
├── main.py
├── requirements.txt
├── README.md
│
└── app/
    ├── app.py                    # Application shell + page navigation
    ├── config.py                 # Columns, sample data, light/dark themes
    │
    ├── pages/
    │   ├── login.py              # Animated login
    │   ├── dashboard_page.py     # Dynamic dashboard
    │   ├── employee_page.py      # CRUD + CSV import/export
    │   ├── search_filter_page.py # Advanced combined filtering
    │   ├── analytics_page.py     # Charts
    │   ├── reports_page.py       # Reports
    │   └── activity_page.py      # Session activity log
    │
    ├── widgets/
    │   ├── animated.py           # Reusable buttons, scrolling, KPI cards
    │   └── header.py             # Reusable page header
    │
    └── services/
        └── csv_store.py           # CSV data layer
```

## Add or modify a page

Create a new class in `app/pages/your_page.py`, then add one navigation
entry and one `elif` route in `Dashboard.navigate()` inside `app/app.py`.

## Data

The project intentionally does **not** use SQLite. Your CSV is the source of truth.
The first six columns are required:

`EmployeeID, Name, Department, Salary, Age, City`

Optional fields supported by the full UI:

`Gender, Email, Phone, JoinDate, Status, Performance`

If optional fields are missing, the CSV service supplies safe defaults.
