import pandas as pd

df = pd.read_csv("employees.csv")

average = df["Salary"].mean()

print("Average Salary:", average)
print("Maximum Salary:", df["Salary"].max())
print("Minimum Salary:", df["Salary"].min())