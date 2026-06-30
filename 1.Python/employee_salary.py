# Employee Salary Calculation

employee_name = input("Enter Employee Name: ")
basic_salary = float(input("Enter Basic Salary: "))

hra = 0.20 * basic_salary
da = 0.10 * basic_salary
gross_salary = basic_salary + hra + da

print("\nEmployee Salary Details")
print("Employee Name :", employee_name)
print("Basic Salary  :", basic_salary)
print("HRA           :", hra)
print("DA            :", da)
print("Gross Salary  :", gross_salary)