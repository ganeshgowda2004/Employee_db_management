from create_employee import create_employee, get_departments, validate_phone, validate_email, validate_hire_date, validate_name, validate_age, validate_salary
from read_employee import read_employees
from update_employee import update_employee
from delete_employee import delete_employee
from performance_review import add_performance_review
from salary_management import update_salary
from update_history import update_history
from db import create_connection

def menu():
    while True:
        print("\nEmployee Management System")
        print("1. Create Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Add Performance Review")
        print("6. Update Salary")
        print("7. Update History")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            employee_id = None
            while employee_id is None:
                try:
                    connection = create_connection()
                    cursor = connection.cursor()
                    employee_id = int(input("Enter employee ID: ").strip())
                    
                    # Check if employee ID already exists in the database
                    cursor.execute("SELECT COUNT(*) FROM employees WHERE id = %s", (employee_id,))


                    exists = cursor.fetchone()[0]
                    connection.commit()
                    cursor.close()
                    connection.close()
                    
                    if exists > 0:
                        print(f"Error: Employee with ID {employee_id} already exists. Please enter a different ID.")
                        employee_id = None  # Reset to prompt again
                except ValueError:
                    print("Error: ID must be a valid number.")
                    employee_id = None
            # Collect and validate employee information
            # Name validation
            name = input("Enter employee name: ")
            while not validate_name(name):
                name = input("Re-enter employee name: ")

            # Age validation
            while True:
                try:
                    age = int(input("Enter employee age: "))
                    if validate_age(age):
                        break  # Exit loop if age is valid
                    else:
                        print("Invalid age. Age must be between 18 and 70.")
                except ValueError:
                    print("Invalid input. Please enter a valid number.")

            role = input("Enter employee role: ")

            # Hire date validation
            hire_date = input("Enter hire date (YYYY-MM-DD): ")
            while not validate_hire_date(hire_date):
                hire_date = input("Re-enter hire date (YYYY-MM-DD): ")

            # Email validation
            email = input("Enter employee email: ")
            while not validate_email(email):
                email = input("Re-enter employee email: ")

            # Phone number validation
            phone = input("Enter employee phone number: ")
            while not validate_phone(phone):
                phone = input("Re-enter employee phone number: ")

            # Department selection
            departments = get_departments()
            department_id = int(input("Choose a department by ID: "))

            # Salary validation
            while True:
                try:
                    salary = float(input("Enter employee starting package: "))
                    if validate_salary(salary):
                        break  # Exit the loop if salary is valid
                    else:
                        print("Invalid salary. Salary must be between 300,000 and 10,000,000.")
                except ValueError:
                    print("Invalid input. Please enter a valid number.")

            # Address input
            address = input("Enter employee address: ")

            # Create employee record
            create_employee(employee_id,name, age, role, hire_date, department_id, salary, phone, email, address)

        elif choice == 2:
            # View employees
            read_employees()

        elif choice == 3:
            # Update employee information
            try:
                employee_id = int(input("Enter employee ID to update: "))
            except ValueError:
                print("Invalid input. Please enter a valid employee ID.")
                continue

            # Name validation (optional for update)
            name = input("Enter new employee name: ")
            if name and not validate_name(name):
                continue  # Skip update if name is invalid

            # Age validation (optional for update)
            while True:
                age_input = input("Enter new employee age: ")
                if age_input == "":
                    age = None
                    break
                try:
                    age = int(age_input)
                    if validate_age(age):
                        break  # Exit loop if age is valid
                    else:
                        print("Invalid age. Age must be between 18 and 70.")
                except ValueError:
                    print("Invalid input. Please enter a valid number or leave blank to skip.")

            role = input("Enter new employee role: ")

            # Department selection (optional for update)
            departments = get_departments()
            try:
                department_id = int(input("Choose a new department by ID: ") or "0")
            except ValueError:
                print("Invalid input. Please enter a valid department ID or leave blank.")
                continue

            # Phone validation (optional for update)
            phone = input("Enter new phone number: ")
            if phone and not validate_phone(phone):
                continue  # Skip update if phone is invalid

            # Email validation (optional for update)
            email = input("Enter new email: ")
            if email and not validate_email(email):
                continue  # Skip update if email is invalid

            address = input("Enter new address: ")

            # Update employee record
            update_employee(employee_id, name or None, age, role or None, department_id or None, phone or None, email or None, address or None)

        elif choice == 4:
            # Delete employee
            try:
                employee_id = int(input("Enter employee ID to delete: "))
                delete_employee(employee_id)
            except ValueError:
                print("Invalid input. Please enter a valid employee ID.")

        elif choice == 5:
            # Add performance review
            try:
                employee_id = int(input("Enter employee ID for review: "))
                review_text = input("Enter performance review: ")
                rating = int(input("Enter rating (1-5): "))
                add_performance_review(employee_id, review_text, rating)
            except ValueError:
                print("Invalid input. Please enter a valid employee ID and rating.")

        elif choice == 6:
            # Update salary
            try:
                employee_id = int(input("Enter employee ID to update salary: "))
                new_salary = float(input("Enter new salary: "))
                if validate_salary(new_salary):
                    update_salary(employee_id, new_salary)
                else:
                    print("Invalid salary. Salary must be between 300,000 and 10,000,000.")
            except ValueError:
                print("Invalid input. Please enter a valid employee ID and salary.")

        elif choice == 7:
            # Update history
            update_history()

        elif choice == 0:
            print("Exiting the program.")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()
