# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Build the employee's full name and complete address by combining strings
# ---------------------------------------------------------------------------
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name

address = '123 Main Street'
address += ', Apartment 4B'

# ---------------------------------------------------------------------------
# Convert numbers to strings to display age and years of experience
# ---------------------------------------------------------------------------
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)

experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)

# ---------------------------------------------------------------------------
# Format a complete employee summary card using an f-string
# ---------------------------------------------------------------------------
position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)

# ---------------------------------------------------------------------------
# Slice the employee code to extract the department, year, and initials
# ---------------------------------------------------------------------------
employee_code = 'DEV-2026-JD-001'
department = employee_code[0:3]
print(department)

year_code = employee_code[4:8]
print(year_code)

initials = employee_code[9:11]
print(initials)