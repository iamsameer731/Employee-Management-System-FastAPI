from fastapi import FastAPI
from model import Employee, Department
from service import (
    get_employees as get_employees_service,
    get_employee as get_employee_service,
    add_employee,
    edit_employee,
    remove_employee,
    update_employee_status,
    add_department,
    get_department_details,
    edit_department,
    remove_department
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Employee Management System API is running"}


@app.get("/employees")
def get_employees():
    return get_employees_service()


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return get_employee_service(employee_id)

@app.post("/employees")
def create_employee(employee: Employee):
    return add_employee(employee)


@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):
    return edit_employee(employee_id, employee)


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    return remove_employee(employee_id)


@app.patch("/employees/{employee_id}/status")
def update_employment_status(employee_id: int, status: str):
    return update_employee_status(employee_id, status)


@app.post("/depatment")
def create_department(department: Department):
    return add_department(department)


@app.get("/department/{department_id}")
def get_department(department_id: int):
    return get_department_details(department_id)


@app.put("/departments/{department_id}")
def update_department(department_id: int, department: Department):
    return edit_department(department_id, department)


@app.delete("/departments/{department_id}")
def delete_department(department_id: int):
    return remove_department(department_id)