import pandas as pd

# Load sales data (.csv or .xlsx)
file_path = "sales_data.csv"

if file_path.endswith(".csv"):
    df = pd.read_csv(file_path)
else:
    df = pd.read_excel(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Format date and numeric columns
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Sales_In"] = pd.to_numeric(df["Sales_In"], errors="coerce").fillna(0)
df["Expenses_Out"] = pd.to_numeric(df["Expenses_Out"], errors="coerce").fillna(0)

# Separate sales and expenses
sales_df = df[df["Sales_In"] > 0].copy()
expenses_df = df[df["Expenses_Out"] > 0].copy()

# Summary metrics
total_sales = sales_df["Sales_In"].sum()
total_expenses = expenses_df["Expenses_Out"].sum()
net_total = total_sales - total_expenses

print(f"Total Sales:    {total_sales:,.2f}")
print(f"Total Expenses: {total_expenses:,.2f}")
print(f"Net Total:      {net_total:,.2f}")

# Group daily sales
daily_summary = sales_df.groupby(sales_df["Date"].dt.date)["Sales_In"].agg(
    Transactions="count",
    Daily_Total="sum"
).reset_index()

# Export clean report to Excel
with pd.ExcelWriter("clean_sales_report.xlsx", engine="openpyxl") as writer:
    daily_summary.to_excel(writer, sheet_name="Daily Summary", index=False)
    sales_df.to_excel(writer, sheet_name="Incoming Sales", index=False)
    expenses_df.to_excel(writer, sheet_name="Expenses", index=False)

print("Report exported to clean_sales_report.xlsx")
