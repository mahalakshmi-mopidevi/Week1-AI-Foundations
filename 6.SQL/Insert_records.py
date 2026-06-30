import sqlite3

conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

employees = [
    (101, "Alice", "IT", 50000),
    (102, "Bob", "HR", 45000),
    (103, "Charlie", "Finance", 60000),
    (104, "David", "Marketing", 55000),
    (105, "Eva", "Sales", 48000)
]

cursor.executemany("INSERT INTO Employee VALUES (?,?,?,?)", employees)

conn.commit()

print("Records inserted successfully!")

conn.close()