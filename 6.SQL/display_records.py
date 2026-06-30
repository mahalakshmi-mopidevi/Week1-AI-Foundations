import sqlite3

# Connect to the database
conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

# Fetch all records
cursor.execute("SELECT * FROM Employee")
rows = cursor.fetchall()

# Display records
print("Employee Records")
print("------------------------------")

for row in rows:
    print("ID        :", row[0])
    print("Name      :", row[1])
    print("Department:", row[2])
    print("Salary    :", row[3])
    print("------------------------------")

# Close connection
conn.close()