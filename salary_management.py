from db import create_connection

def update_salary(employee_id, new_salary):
    connection = create_connection()
    cursor = connection.cursor()

    query = "INSERT INTO salary_history (employee_id, salary, change_date) VALUES (%s, %s, CURDATE())"
    cursor.execute(query, (employee_id, new_salary))
    connection.commit()

    print("Employee salary updated successfully.")
    
    cursor.close()
    connection.close()

if __name__ == "__main__":
    employee_id = int(input("Enter employee ID to update salary: "))
    new_salary = float(input("Enter new salary: "))
    
    update_salary(employee_id, new_salary)