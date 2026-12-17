# Personal Profile & Savings Calculator

# Collect User Information

name = input("Enter your name: ")

age = input("Enter your age: ")

monthly_savings = input("Enter your monthly savings: ")

# Convert inputs into appropriate data types

age = int(age)

monthly_savings = float(monthly_savings)

# Calculate annual savings

annual_savings = monthly_savings * 12 

# Check whether a name was provided

has_name = bool(name)

print("Name provided:", has_name)

# Generate Personal Report

report = "Hello " + name + "!"

report = report + " You are " + str(age) + " years old " + "."

report = report + "Your monthly savings are Rs." + str(monthly_savings) + "."

report = report + " Your annual savings are Rs." + str(annual_savings) + "."

print()
print("----- PERSONAL PROFILE -----")
print(report)























