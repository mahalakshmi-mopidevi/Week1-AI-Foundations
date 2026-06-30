import sqlite3

conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE Employee (
    EmpID INTEGER PRIMARY KEY,
    Name TEXT,
    Department TEXT,
    Salary INTEGER
)
""")

print("Table Created Successfully!")

conn.commit()
conn.close()