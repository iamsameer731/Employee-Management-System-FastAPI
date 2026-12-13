
from fastapi import FastAPI
from database import get_connection

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Employee Management System API is running"}


@app.get("/employees")
def get_employees():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM dbo.company_employees")

    employees = cursor.fetchall()

    connection.close()

    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM dbo.company_employees WHERE employeeId = ?",
        (employee_id,)
    )

    employee = cursor.fetchone()

    connection.close()

    if employee is None:
        return {"message": "Employee not found"}

    return {
        "employeeId": employee.employeeId,
        "firstName": employee.firstName,
        "lastName": employee.lastName,
        "email": employee.email,
        "phone": employee.phone,
        "departmentId": employee.departmentId,
        "designation": employee.designation,
        "dateOfJoining": employee.dateOfJoining,
        "employmentType": employee.employmentType,
        "managerId": employee.managerId,
        "status": employee.status
    }

from pydantic import BaseModel

class Employee(BaseModel):
    employeeId: int
    firstname: str
    lastname: str
    email: str
    phone: str
    department: int
    designation: str
    dateofjoining: str
    employmentType: str
    managerId: int | None = None
    status: str





@app.post("/employees")
def create_employee(employee: Employee):

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO dbo.company_employees
            (
                employeeid,
                firstname,
                lastname,
                email,
                phone,
                departmentId,
                designation,
                dateOfJoining,
                employmentType,
                managerId,
                status,
                createdAt,
                updatedAt
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, GETDATE(), GETDATE())
            """,
            (
                employee.employeeId,
                employee.firstname,
                employee.lastname,
                employee.email,
                employee.phone,
                employee.department,
                employee.designation,
                employee.dateofjoining,
                employee.employmentType,
                employee.managerId,
                employee.status
            )
        )

        connection.commit()

        return {"message": "Employee created successfully"}

    except Exception as e:
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()






@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):



    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE dbo.company_employees
            SET
                firstname = ?,
                lastname = ?,
                email = ?,
                phone = ?,
                departmentId = ?,
                designation = ?,
                dateOfJoining = ?,
                employmentType = ?,
                managerId = ?,
                status = ?
            WHERE employeeid = ?
            """,
            (
                employee.firstname,
                employee.lastname,
                employee.email,
                employee.phone,
                employee.department,
                employee.designation,
                employee.dateofjoining,
                employee.employmentType,
                employee.managerId,
                employee.status,
                employee_id
            )
        )

        connection.commit()

        return {"message": "Employee updated successfully"}

    except Exception as e:
        print("PUT ERROR:", e)
        raise

    finally:
        if connection:
            connection.close()


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    


    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM dbo.company_employees WHERE employeeid = ?",
            (employee_id,)
        )

        connection.commit()
        connection.close()

        return {"message": "Employee deleted successfully"}

    except Exception as e:
        print("error:", e)
        return{"error":str(e)}



@app.patch("/employees/{employee_id}/status")
def update_employment_status(employee_id: int, status: str):

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE dbo.company_employees SET status = ? WHERE employeeid = ?",
            (status, employee_id)
        )

        connection.commit()
        connection.close()

        return {"message": "Employee status updated successfully"}

    except Exception as e:
        print("error:", e)
        return {"error": str(e)}



from pydantic import BaseModel

class Department(BaseModel):

    departmentId: int
    departmentName: str

@app.post("/depatment")
def create_department(department: Department):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT dbo.departments
        (departmentId, departmentName)
        VALUES (?, ?)
        """,
        (department.departmentId, department.departmentName)
    )

    connection.commit()
    connection.close()

    return{"message":"Department added successfully"}



@app.get("/department/{department_id}")
def get_department(department_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM dbo.departments WHERE departmentId = ?",
        (department_id,)
    )

    department = cursor.fetchone()

    connection.close()

    if department:
        return {
             "departmentId": department[0],
            "departmentName": department[1]
        }
    else:
        return{"message":"Department not found"}



    

@app.put("/departments/{department_id}")
def update_department(department_id:int, department:Department):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "update dbo.departments Set departmentName = ? Where departmentId = ?",
        (department.departmentName, department_id)


    )

    connection.commit()
    connection.close()

    return{"message":"department Update successfully"}



@app.delete("/departments/{department_id}")
def delete_department(department_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM dbo.departments Where departmentId = ?",
        (department_id,)

    )

    connection.commit()
    connection.close()

    return {"message": "department delete successfully"}
