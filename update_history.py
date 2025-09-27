from db import create_connection
from prettytable import PrettyTable

def update_history():
    connection = create_connection()
    cursor = connection.cursor()

    # Query to retrieve all updates from employee_backup
    query = """
        SELECT employee_id, name, age, role, department_id, hire_date, backup_date, backup_reason, is_deleted
        FROM employee_backup
        ORDER BY backup_date DESC
    """
    cursor.execute(query)

    # Fetch all results
    records = cursor.fetchall()

    # Define the table structure
    table = PrettyTable()
    table.field_names = ["S.No", "Employee ID", "Name", "Age", "Role", "Department ID", "Hire Date", "Backup Date", "Reason", "Is Deleted"]

    # Populate the table with data
    for index, record in enumerate(records, start=1):
        employee_id, name, age, role, department_id, hire_date, backup_date, backup_reason, is_deleted = record
        table.add_row([index, employee_id, name, age, role, department_id, hire_date, backup_date, backup_reason, is_deleted])

    # Display the table
    if records:
        print(table)
    else:
        print("No update history found.")

    cursor.close()
    connection.close()

if __name__ == "__main__":
    update_history()
