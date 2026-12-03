import numpy as np
import pandas as pd

data = [['Employee', 'Department', 'Salary', 'Performance'],
        ['Amit', 'IT', 70000, 82],
        ['Neha', 'IT', 85000, 91],
        ['Raj', 'HR', 60000, 76],
        ['Priya', 'HR', 75000, 88],
        ['Karan', 'Sales', 55000, 72],
        ['Meera', 'Sales', 65000, 85]]

df = pd.DataFrame(data)
avg_sal = df.groupby("Department")["Salary"].mean()

sal_array = np.array(df.colums("Salary")[1:])

df.colums("Bonus") = df.colums("Salary")*0.1
print(df)

highest_score = df.idxmax(axis=0)["Performance"]

print(avg_sal)