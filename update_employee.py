from db import create_connection
from create_employee import get_departments

def get_current_employee_details(employee_id):
    connection = create_connection()
    cursor = connection.cursor()

    query = "SELECT name, age, role, department_id FROM employees WHERE id = %s"
    cursor.execute(query, (employee_id,))
    current_details = cursor.fetchone()
    cursor.close()
    connection.close()
    
    return current_details

def get_current_contact_details(employee_id):
    connection = create_connection()
    cursor = connection.cursor()

    query = "SELECT phone, email, address FROM employee_contact WHERE employee_id = %s"
    cursor.execute(query, (employee_id,))
    contact_details = cursor.fetchone()
    cursor.close()
    connection.close()
    
    return contact_details

def update_employee(employee_id, name, age, role, department_id, phone, email, address):
    # Fetch current details if fields are left blank
    current_employee_details = get_current_employee_details(employee_id)
    current_contact_details = get_current_contact_details(employee_id)
    
    # Use existing values if new values are not provided
    name = name if name is not None else current_employee_details[0]
    age = age if age is not None else current_employee_details[1]
    role = role if role is not None else current_employee_details[2]
    department_id = department_id if department_id is not None else current_employee_details[3]
    
    phone = phone if phone is not None else current_contact_details[0]
    email = email if email is not None else current_contact_details[1]
    address = address if address is not None else current_contact_details[2]

    connection = create_connection()
    cursor = connection.cursor()

    # Update employee details in the employees table
    employee_query = """
        UPDATE employees 
        SET name = %s, age = %s, role = %s, department_id = %s 
        WHERE id = %s
    """
    cursor.execute(employee_query, (name, age, role, department_id, employee_id))

    # Update contact details in the employee_contact table
    contact_query = """
        UPDATE employee_contact 
        SET phone = %s, email = %s, address = %s 
        WHERE employee_id = %s
    """
    cursor.execute(contact_query, (phone, email, address, employee_id))

    connection.commit()
    print(f"Employee with ID {employee_id} updated successfully.")

    cursor.close()
    connection.close()


if __name__ == "__main__":
    employee_id = int(input("Enter employee ID to update: "))

    current_employee_details = get_current_employee_details(employee_id)
    current_contact_details = get_current_contact_details(employee_id)

    # Prompting user for new details or retaining current values
    name = input(f"Enter new employee name (current: {current_employee_details[0]}): ")
    name = name or None  # Set to None if no input is provided

    age_input = input(f"Enter new employee age (current: {current_employee_details[1]}): ")
    age = int(age_input) if age_input else None

    role = input(f"Enter new employee role (current: {current_employee_details[2]}): ")
    role = role or None

    departments = get_departments()
    department_id_input = input(f"Choose a new department by ID (current: {current_employee_details[3]}): ")
    department_id = int(department_id_input) if department_id_input else None

    phone = input(f"Enter new phone number (current: {current_contact_details[0]}): ")
    phone = phone or None

    email = input(f"Enter new email (current: {current_contact_details[1]}): ")
    email = email or None

    address = input(f"Enter new address (current: {current_contact_details[2]}): ")
    address = address or None

    update_employee(employee_id, name, age, role, department_id, phone, email, address)
