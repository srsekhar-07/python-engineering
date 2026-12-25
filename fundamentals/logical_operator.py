# ---------- Understanding Logical Operator ----------- #

# AND Operator

# Exercise 1 — Library Entry System

print()

visitor_age = 20
has_library_card = True
age_eligible = visitor_age >= 18
can_enter = age_eligible and has_library_card

print(age_eligible)
print(has_library_card)
print(can_enter)
print(type(can_enter))

## Excercise 2 - Two Condition Challenge 
print()
text = "Online course Eligiblity "

print()

student_age = 19
age_eligible = student_age >= 18
payment_completed = False
course_access = age_eligible and payment_completed

print(text)
print(age_eligible)
print(payment_completed)
print(course_access)
print(type(course_access))

# Exercise 3 — Travel Eligibility

print()
text = "Adventure Trip Travel Eligibility: "
print()

traveler_age = 22 
age_eligible = traveler_age >= 18
available_budget = 4500
budget_eligible = available_budget >= 5000

trip_eligible = age_eligible and budget_eligible

print(text)
print(age_eligible)
print(budget_eligible)
print(trip_eligible)
print(type(trip_eligible))

# Excercise 4 - Employee Payroll Approval System

print()
text = "Employee Monthly Payroll"
print()

working_days = int(input("Completed Working Days: "))
print()
approved_by_HR = input("HR has approved the attendance: ")
print()

working_days_eligible = working_days >= 23

hr_approval = approved_by_HR == "yes"

payroll_approved = working_days_eligible and hr_approval

print(text)
print(working_days_eligible)
print(hr_approval)
print(payroll_approved)
print(type(payroll_approved))

print()

# -------- OR logical operator ----------

# Exercise 1: Vendor Document Verification System

print()

text = " ---- Business Management System ---- "
print()
print()


gst_certificate = input("Do you have GST Certificate: ")
print()
business_certificate_submitted = input("Is Business Registration Certificate Submitted: ")

has_gst_certificate = gst_certificate == "yes"
has_business_certifiacte_submitted = business_certificate_submitted == "yes"

review_eligible = has_gst_certificate or  has_business_certifiacte_submitted

print()
print(text)
print()
print(has_gst_certificate)
print(has_business_certifiacte_submitted)
print(review_eligible)
print(type(review_eligible))


print()


# Exercise 2 – Customer Payment Eligibility System
print()
text = " ----- Express Payment Service ----- "
print()

text_1 = "---------- CUSTOMER PAYMENT ELIGIBILITY  SYSTEM --------"

print(text_1)

print()
bank_account = input("Do You Have A Bank Account ? : ")
print()
digital_wallet = input("Is your Digital Wallet Approved ? : ")

bank_account_verification = bank_account == "yes"

digital_wallet_approval = digital_wallet == "yes"

express_payment_eligible = bank_account_verification or digital_wallet_approval


print()
print(text)
print()
print(bank_account_verification)
print(digital_wallet_approval)
print(express_payment_eligible)
print(type(express_payment_eligible))

print()

# ------------- NOT logical operator -------------

print()

# Exercise 1: Automated Backup Alert System

text = " ----------- Monitoring System ------------ "
print(text)

print()

takes_input = input("Was the database backup completed successfully?: ")

print()

database_checked = takes_input == "yes"

alert_required = not database_checked

print()

print(database_checked)
print(alert_required)
print(type(database_checked))
print(type(alert_required))

# Exercise 2 — Employee Access Security System

print()

text = "------------- EMPLOYEE ACCESS SECURITY SYSTEM -------------"
print(text) 

print()

text_2 = "----------- Security Check ------------ "

print()

checking_account = input("Is the employee account suspended?: ") 
print()
account_checked = checking_account == "yes"

access_granted = not account_checked

print(text_2)
print()
print(account_checked)
print(access_granted)
print(type(account_checked))
print(type(access_granted))

# Topic: ----------- COMBINING LOGICAL OPEARTOR -------------


# Practical Exercise 1 — Corporate Employee Access System

print()
text3 = "---------------------- EMPLOYEE PORTAL -------------------- "
print(text3)
print()

text5 = "-------------------- SECURITY CHECK -------------------"


is_id_verified = input("IS your ID verified?: ")

account_active = input("IS employee account active?: ")

admin_approval = input("Does employee have administrator approval?: ")

checking_account = input("Is employee account suspended?: ")

id_checked = is_id_verified == "yes"
account_status = account_active == "yes"
admin_approved = admin_approval == "yes"
account_suspended = checking_account == "yes"
access_granted = id_checked and account_status and admin_approved and not account_suspended

print(text5)
print(id_checked)
print(account_status)
print(admin_approved)
print(account_suspended)
print(access_granted)
print(type(id_checked))
print(type(account_status))
print(type(admin_approved))
print(type(account_suspended))
print(type(access_granted))






















