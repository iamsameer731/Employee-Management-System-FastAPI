from  pydantic import BaseModel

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

class Department(BaseModel):
    departmentId: int
    departmentName: str
