import pandas as pd

df = pd.read_csv("employees.csv")

df["Bonus"] = df["Salary"] * 0.10

print(df)

df.to_csv("updated_employees.csv", index=False)

print("\nUpdated file saved successfully.")