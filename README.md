# Loan Inflow Automation

This script automates:
- Reading loan data from Excel
- Storing it in MS Access DB
- Assigning work to users
- Generating a production tracker


## Tech Used
- Python
- Pandas
- NumPy
- pyodbc
- Microsoft Access

## Folder Structure

project/
│
├── Excel data/
│   └── Inflow loans.xlsx
├── Access DB/
│   └── inflow.accdb
├── inflow.py
└── README.md


## What It Does

1. Reads Excel sheet "loan inflow"
2. Cleans data (lowercase + removes nulls)
3. Inserts raw data into `loans` table
4. Assigns processers:
   - Fixed assignment (hardcoded)
   - Remaining → round-robin
5. Creates output file:
   Production_tracker_<date>.xlsx
6. Inserts final data into `trackers` table


## How to Run

Install dependencies:
pip install pandas numpy pyodbc

Run script:
python inflow.py


## Important Notes

- File paths are hardcoded
- No error handling
- No duplicate checks
- Access DB must already have tables:
  - loans
  - trackers


## Improvements Needed

- Add error handling
- Remove hardcoding
- Use better DB (SQL Server/Postgres)
- Add logging
- Optimize insert (avoid iterrows)


## Summary

Simple automation script.
Works for small use cases.
Not production-ready.
