import mysql.connector

def create_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='ganesh@2004',
        database='employee_management_db',
        port=3305
    )
    return connection
