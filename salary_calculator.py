print("===== Salary Calculator =====")

employee_name = input("Enter Employee Name: ")
basic_salary = float(input("Enter Basic Salary: "))

# Allowances
hra = basic_salary * 0.20
da = basic_salary * 0.10
ta = basic_salary * 0.05

# Gross Salary
gross_salary = basic_salary + hra + da + ta

# Deductions
pf = basic_salary * 0.12
tax = basic_salary * 0.05

total_deduction = pf + tax

# Net Salary
net_salary = gross_salary - total_deduction

print("\n===== Salary Slip =====")
print("Employee Name :", employee_name)
print("Basic Salary  :", basic_salary)
print("HRA           :", hra)
print("DA            :", da)
print("TA            :", ta)
print("Gross Salary  :", gross_salary)
print("PF Deduction  :", pf)
print("Tax Deduction :", tax)
print("Total Deduction :", total_deduction)
print("Net Salary    :", net_salary)