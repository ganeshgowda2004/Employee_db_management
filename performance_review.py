from db import create_connection

def add_performance_review(employee_id, review_text, rating):
    connection = create_connection()
    cursor = connection.cursor()

    query = "INSERT INTO performance_reviews (employee_id, review_date, review_text, rating) VALUES (%s, CURDATE(), %s, %s)"
    cursor.execute(query, (employee_id, review_text, rating))
    connection.commit()

    print("Performance review added successfully.")
    
    cursor.close()
    connection.close()

if __name__ == "__main__":
    employee_id = int(input("Enter employee ID for review: "))
    review_text = input("Enter performance review: ")
    rating = int(input("Enter rating (1-5): "))

    add_performance_review(employee_id, review_text, rating)
