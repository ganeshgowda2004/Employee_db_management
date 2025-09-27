from db import create_connection
from datetime import datetime, timedelta

def create_employee(employee_id, name, age, role, hire_date, department_id, salary, phone, email, address):
    connection = create_connection()
    cursor = connection.cursor()

    # Insert employee details
    employee_query = "INSERT INTO employees (id, name, age, role, hire_date, department_id) VALUES (%s, %s, %s, %s, %s, %s)"
    cursor.execute(employee_query, (employee_id, name, age, role, hire_date, department_id))
    
    # Insert salary details
    salary_query = "INSERT INTO salary_history (employee_id, salary, change_date) VALUES (%s, %s, CURDATE())"
    cursor.execute(salary_query, (employee_id, salary))

    # Insert contact details
    contact_query = "INSERT INTO employee_contact (employee_id, phone, email, address) VALUES (%s, %s, %s, %s)"
    cursor.execute(contact_query, (employee_id, phone, email, address))

    connection.commit()

    print("Employee created successfully.")
    
    cursor.close()
    connection.close()

def get_departments():
    connection = create_connection()
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM departments")
    departments = cursor.fetchall()
    
    print("Departments:")
    for department in departments:
        print(f"{department[0]}: {department[1]}")

    print("0: Other (Enter your custom job role)")
    
    cursor.close()
    connection.close()
    return departments

def add_custom_job_role(custom_role):
    connection = create_connection()
    cursor = connection.cursor()

    # Insert the custom role into the departments table
    cursor.execute("INSERT INTO departments (name) VALUES (%s)", (custom_role,))
    connection.commit()

    # Get the ID of the newly inserted custom department
    cursor.execute("SELECT LAST_INSERT_ID()")
    new_department_id = cursor.fetchone()[0]
    
    print(f"Custom job role '{custom_role}' added with department ID {new_department_id}.")
    
    cursor.close()
    connection.close()
    
    return new_department_id

def validate_name(name):
    if len(name) > 3 and name.isalpha():
        return True
    else:
        print("Error: Name must be at least 3 characters long and contain only alphabets.")
        return False

def validate_age(age):
    if 18 < age < 70:
        return True
    else:
        print("Error: Age must be above 18 and below 70.")
        return False

def validate_hire_date(hire_date):
    try:
        hire_date_obj = datetime.strptime(hire_date, "%Y-%m-%d")
        current_date = datetime.now()
        max_future_date = current_date + timedelta(days=180)  # 6 months from now

        if current_date <= hire_date_obj <= max_future_date:
            return True
        else:
            print("Error: Hire date must be within the next 6 months from today.")
            return False
    except ValueError:
        print("Error: Invalid date format. Please enter the date in YYYY-MM-DD format.")
        return False

def validate_email(email):
    if "@" in email and email.endswith(".com"):
        return True
    else:
        print("Error: Email must contain '@' and end with '.com'.")
        return False

def validate_phone(phone):
    if phone.isdigit() and len(phone) == 10:
        if all(d == phone[0] for d in phone) or phone in "1234567890" or phone in "0987654321" or phone in "9876543210":
            print("Error: Phone number should not be in a sequence or all the same digits.")
            return False
        return True
    else:
        print("Error: Phone number must be 10 digits.")
        return False

def validate_salary(salary):
    if 300000 <= salary <= 10000000:
        return True
    else:
        print("Error: Salary must be between 300,000 and 10,000,000.")
        return False

if __name__ == "__main__":
    # Validate employee ID
    employee_id = None
    while employee_id is None:
        try:
            employee_id = int(input("Enter employee ID: ").strip())
        except ValueError:
            print("Error: ID must be a valid number.")

    # Validate employee name
    name = ""
    while not name:
        name = input("Enter employee name: ").strip()
        if not validate_name(name):
            name = ""

    # Validate age
    age = None
    while age is None:
        try:
            age = int(input("Enter employee age: ").strip())
            if not validate_age(age):
                age = None
        except ValueError:
            print("Error: Age must be a valid number.")

    role = ""
    while not role:
        role = input("Enter employee role: ").strip()
        if not role:
            print("Error: Role cannot be empty.")

    # Validate hire date
    hire_date = ""
    while not hire_date:
        hire_date = input("Enter hire date (YYYY-MM-DD): ").strip()
        if not validate_hire_date(hire_date):
            hire_date = ""

    # Validate email
    email = ""
    while not email:
        email = input("Enter employee email: ").strip()
        if not validate_email(email):
            email = ""

    # Validate phone number
    phone = ""
    while not phone:
        phone = input("Enter employee phone number: ").strip()
        if not validate_phone(phone):
            phone = ""

    departments = get_departments()
    department_id = None
    while department_id is None:
        try:
            department_id = int(input("Choose a department by ID: ").strip())
        except ValueError:
            print("Error: Please enter a valid department ID.")

    # Validate salary
    salary = None
    while salary is None:
        try:
            salary = float(input("Enter employee starting package: ").strip())
            if not validate_salary(salary):
                salary = None
        except ValueError:
            print("Error: Salary must be a valid number.")

    address = ""
    while not address:
        address = input("Enter employee address: ").strip()
        if not address:
            print("Error: Address cannot be empty.")

    create_employee(employee_id, name, age, role, hire_date, department_id, salary, phone, email, address)
