import pandas as pd

df = pd.read_csv("employees.csv")

it_employees = df[df["Department"] == "IT"]

print("IT Employees")
print(it_employees)