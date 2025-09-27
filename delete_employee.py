from db import create_connection

def backup_employee(employee):
    connection = create_connection()
    cursor = connection.cursor()

    # Backup employee data before deletion
    backup_query = """
    INSERT INTO employee_backup (employee_id, name, age, role, department_id, hire_date, backup_reason, is_deleted)
    VALUES (%s, %s, %s, %s, %s, %s, 'delete', 0);
    """
    try:
        cursor.execute(backup_query, (employee[0], employee[1], employee[2], employee[3], employee[4], employee[5]))
        connection.commit()
    except Exception as e:
       # print(f"Failed to backup employee: {e}")
        connection.rollback()
    finally:
        cursor.close()
        connection.close()

def delete_employee(employee_id):
    connection = create_connection()
    cursor = connection.cursor()

    try:
        # Check if employee exists before attempting to delete
        cursor.execute("SELECT * FROM employees WHERE id = %s", (employee_id,))
        employee = cursor.fetchone()

        if employee is None:
            print(f"No employee found with ID {employee_id}.")
            return
        
       # backup_employee(employee_id)


        # Delete employee from employees table
        delete_query = "DELETE FROM employees WHERE id = %s"
        cursor.execute(delete_query, (employee_id,))
        connection.commit()

        print(f"Employee with ID {employee_id} deleted successfully.")

    except Exception as e:
       # print(f"An error occurred: {e}")
        connection.rollback()  # Rollback in case of error

    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    try:
        employee_id = int(input("Enter employee ID to delete: "))
        delete_employee(employee_id)
    except ValueError:
        print("Please enter a valid integer for the employee ID.")
