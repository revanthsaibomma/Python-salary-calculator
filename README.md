# Python Salary Calculator

A simple Python project that calculates an employee's salary based on the basic salary. It computes allowances, deductions, gross salary, and net salary. This project is ideal for beginners learning Python, Git, and GitHub.

---

## Features

- Accepts employee name and basic salary
- Calculates:
  - HRA (20% of Basic Salary)
  - DA (10% of Basic Salary)
  - TA (5% of Basic Salary)
- Calculates Gross Salary
- Calculates Deductions:
  - PF (12% of Basic Salary)
  - Tax (5% of Basic Salary)
- Displays Net Salary

---

## Project Structure

```
python-salary-calculator/
│
├── salary_calculator.py
├── README.md
├── .gitignore
└── venv/
```

---

## Technologies Used

- Python 3.x
- Git
- GitHub

---

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/python-salary-calculator.git
```

### 2. Navigate to the Project Folder

```bash
cd python-salary-calculator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### 5. Run the Program

```bash
python salary_calculator.py
```

---

## Sample Output

```
===== Salary Calculator =====

Enter Employee Name: Revanth
Enter Basic Salary: 50000

===== Salary Slip =====

Employee Name : Revanth
Basic Salary  : 50000.0
HRA           : 10000.0
DA            : 5000.0
TA            : 2500.0
Gross Salary  : 67500.0
PF Deduction  : 6000.0
Tax Deduction : 2500.0
Total Deduction : 8500.0
Net Salary    : 59000.0
```

---

## Salary Calculation Formula

- **HRA** = 20% of Basic Salary
- **DA** = 10% of Basic Salary
- **TA** = 5% of Basic Salary
- **Gross Salary** = Basic Salary + HRA + DA + TA
- **PF** = 12% of Basic Salary
- **Tax** = 5% of Basic Salary
- **Net Salary** = Gross Salary − (PF + Tax)

---

## Learning Objectives

This project helps you learn:

- Python Variables
- User Input
- Arithmetic Operations
- Output Formatting
- Git Basics
- GitHub Workflow
- Virtual Environment

---

## Author

**Revanth Sai Bomma**

GitHub: https://github.com/revanthsaibomma

---

## License

This project is created for learning and educational purposes.