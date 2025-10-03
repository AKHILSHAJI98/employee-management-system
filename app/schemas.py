from pydantic import BaseModel, EmailStr
from typing import Optional

class EmployeeCreateSchema(BaseModel):
    name : str
    email : EmailStr
    age : int
    department : str

class EmployeeUpdateSchema(BaseModel):
    name : Optional[str] = None
    email : Optional[EmailStr] = None
    age : Optional[int] = None
    department : Optional[str] = None

class EmployeeResponseSchema(BaseModel):
    id : int
    name : str
    email : EmailStr
    age : int
    department : str 

    model_config = {"from_attributes": True}