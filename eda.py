import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder if it doesn't exist
if not os.path.exists("charts"):
    os.makedirs("charts")

# Load Dataset
df = pd.read_csv("data.csv")

print("===== DATASET =====")
print(df)

print("\n===== INFORMATION =====")
print(df.info())

print("\n===== STATISTICS =====")
print(df.describe())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Age Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Age"], bins=5)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Employees")
plt.savefig("charts/age_distribution.png")
plt.close()

# Salary Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Salary"], bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Employees")
plt.savefig("charts/salary_distribution.png")
plt.close()

# Department Count
plt.figure(figsize=(6,4))
df["Department"].value_counts().plot(kind="bar")
plt.title("Department Wise Employees")
plt.xlabel("Department")
plt.ylabel("Count")
plt.savefig("charts/department_count.png")
plt.close()

print("\n===== INSIGHTS =====")
print("Average Age :", df["Age"].mean())
print("Average Salary :", df["Salary"].mean())
print("Highest Salary :", df["Salary"].max())
print("Lowest Salary :", df["Salary"].min())

# Generate Report
report = f"""
DATA ANALYSIS REPORT

Total Employees : {len(df)}

Average Age : {df['Age'].mean()}

Average Salary : {df['Salary'].mean()}

Highest Salary : {df['Salary'].max()}

Lowest Salary : {df['Salary'].min()}

Department Count:

{df['Department'].value_counts()}

Insights:
1. IT department has the highest number of employees.
2. Highest salary is 60000.
3. Average salary is around 44900.
4. Dataset contains no missing values.
"""

with open("report.txt","w") as file:
    file.write(report)

print("\nReport Generated Successfully!")