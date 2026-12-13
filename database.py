import pyodbc

def get_connection():
    connection = pyodbc.connect(
        "Driver={ODBC Driver 18 for SQL Server};"
        "Server=LAPTOP-0DPUCF7B\SQLEXPRESS;"
        "Database=Employee Management DB;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return connection

