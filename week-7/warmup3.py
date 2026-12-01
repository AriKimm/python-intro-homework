import os

print(os.getcwd())

file_path = os.path.join('data', 'expenses.csv')

if os.path.exists(file_path):
    print('expenses.csv found.')
else:
    print('expenses.csv not found.')

print(file_path)
