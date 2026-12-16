
from view import get_all_employees, get_employee_by_id
from view import create_employee, update_employee
from view import delete_employee, update_employment_status
from view import create_department
from view import get_department as get_department_from_view
from view import update_department, delete_department


def get_employees():
    return get_all_employees()


def get_employee(employee_id):
    return get_employee_by_id(employee_id)


def add_employee(employee):
    return create_employee(employee)


def edit_employee(employee_id, employee):
    return update_employee(employee_id, employee)


def remove_employee(employee_id):
    return delete_employee(employee_id)


def update_employee_status(employee_id, status):
    return update_employment_status(employee_id, status)


def add_department(department):
    return create_department(department)


def get_department_details(department_id):
    return get_department_from_view(department_id)


def edit_department(department_id, department):
    return update_department(department_id, department)


def remove_department(department_id):
    return delete_department(department_id)
