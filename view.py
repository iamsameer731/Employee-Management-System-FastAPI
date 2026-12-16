
from database import get_connection


def get_all_employees():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM dbo.company_employees")

    employees = cursor.fetchall()

    connection.close()

    return employees


def get_employee_by_id(employee_id):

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


def create_employee(employee):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO dbo.company_employees
        (
            employeeid, firstname, lastname, email, phone,
            departmentId, designation, dateOfJoining,
            employmentType, managerId, status,
            createdAt, updatedAt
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
    connection.close()

    return {"message": "Employee created successfully"}


def update_employee(employee_id, employee):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE dbo.company_employees
        SET firstname = ?,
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
    connection.close()

    return {"message": "Employee updated successfully"}


def delete_employee(employee_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM dbo.company_employees WHERE employeeid = ?",
        (employee_id,)
    )

    connection.commit()
    connection.close()

    return {"message": "Employee deleted successfully"}


def update_employment_status(employee_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE dbo.company_employees SET status = ? WHERE employeeid = ?",
        (status, employee_id)
    )

    connection.commit()
    connection.close()

    return {"message": "Employee status updated successfully"}


def create_department(department):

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

    return {"message": "Department added successfully"}


def get_department(department_id):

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

    return {"message": "Department not found"}


def update_department(department_id, department):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE dbo.departments SET departmentName = ? WHERE departmentId = ?",
        (department.departmentName, department_id)
    )

    connection.commit()
    connection.close()

    return {"message": "department Update successfully"}


def delete_department(department_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM dbo.departments WHERE departmentId = ?",
        (department_id,)
    )

    connection.commit()
    connection.close()

    return {"message": "department delete successfully"}
