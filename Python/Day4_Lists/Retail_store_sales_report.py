"""1. Problem statement
You are developing a sales reporting system for a retail store. The store maintains its daily sales amounts in a Python list, 
where each element represents the total sales for a particular day, arranged from oldest to newest.

The store manager wants to perform two tasks:
- Check the sales amount of a particular day.
- Generate a sales report covering a specific range of days.
Sometimes, the manager wants to check recent sales without knowing the total number of records. 
For example, checking yesterday's sales or retrieving the last three recorded days. 
Therefore, your system must also support negative indices.

Your responsibility is to develop a program that retrieves an individual sales record 
and generates a range-based sales report without modifying the original sales data."""

sales = list(map(int, input("Enter daily sales: ").split()))
individual_index = int(input('Enter individual index: '))
start_index = int(input('Enter report start index: '))
stop_index = int(input('Enter report stop index: '))

sales_report = sales[start_index:stop_index]

if individual_index >= len(sales) or individual_index < -len(sales):
    print("Invalid index")
else:
    print(f"Individual sales: {sales[individual_index]}")

print(f"Sales report: {sales_report}")