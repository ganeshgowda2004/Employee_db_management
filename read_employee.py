from db import create_connection
from prettytable import PrettyTable

def read_employees():
    connection = create_connection()
    cursor = connection.cursor()

    query = """
    SELECT 
    employees.id, 
    employees.name, 
    employees.age, 
    employees.role, 
    departments.name AS department_name, 
    employees.hire_date, 
    (SELECT salary 
     FROM salary_history 
     WHERE employee_id = employees.id 
     ORDER BY change_date DESC 
     LIMIT 1) AS salary,
    employee_contact.phone, 
    employee_contact.email, 
    employee_contact.address,
    (SELECT review_text 
     FROM performance_reviews 
     WHERE employee_id = employees.id 
     ORDER BY review_date DESC 
     LIMIT 1) AS latest_review_text,
    (SELECT rating 
     FROM performance_reviews 
     WHERE employee_id = employees.id 
     ORDER BY review_date DESC 
     LIMIT 1) AS latest_rating
FROM 
    employees
LEFT JOIN 
    departments ON employees.department_id = departments.id
LEFT JOIN 
    employee_contact ON employees.id = employee_contact.employee_id;
    """
    cursor.execute(query)
    result = cursor.fetchall()

    # Initialize PrettyTable and define the column names
    table = PrettyTable()
    table.field_names = ["ID", "Name", "Age", "Role", "Department", "Hire Date", "Salary", "Phone", "Email", "Address", "Latest Review Text", "Latest Rating"]

    # Add rows to the table
    for row in result:
        table.add_row(row)

    # Print the table in tabular format
    print(table)

    cursor.close()
    connection.close()

if __name__ == "__main__":
    read_employees()
