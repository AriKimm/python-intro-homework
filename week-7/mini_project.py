import os
import csv
import sys
from datetime import datetime

file_path = 'data/expenses.csv'

if not os.path.exists(file_path):
    print('Error: expenses.csv not found.')
    sys.exit()

expenses = []

with open(file_path, 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        expenses.append(row)

for expense in expenses:
    expense['amount'] = float(expense['amount'])

food_expenses = [expense for expense in expenses if expense['category'] == 'Food']

total = sum(expense['amount'] for expense in food_expenses)

now = datetime.now()
today = now.strftime('%B %d, %Y')

with open('food_report.txt', 'w') as file:
    file.write(f'Food Expense Report - generated {today}\n')

    for expense in food_expenses:
        file.write(f'{expense['date']}: ${expense['amount']: .2f}\n')
    
    file.write(f'Total: ${total:.2f}\n')