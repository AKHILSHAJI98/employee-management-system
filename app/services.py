from schemas import EmployeeCreateSchema
from schemas import EmployeeUpdateSchema
from schemas import EmployeeResponseSchema
from sqlalchemy.orm import Session
from models import Employee
from fastapi import HTTPException
from fastapi import status
from messages import USER_CREATED
from messages import EMPLOYEE_NOT_FOUND
from messages import EMPLOYEE_UPDATED
from messages import EMAIL_EXIST
from messages import EMPLOYEE_DELETED
import csv
import io
from fastapi.responses import StreamingResponse, JSONResponse
from messages import INVALID_FORMAT
from typing import List
from messages import NO_EMPLOYEE


class EmployeeService:
    def create_employees(self, request:EmployeeCreateSchema, db_session:Session):
        try:
            data = Employee(
                name = request.name,
                email = request.email,
                age = request.age,
                department = request.department
            )
            db_session.add(data)
            db_session.commit()
            return {'message' : USER_CREATED}
        except Exception as e:
            db_session.rollback()
            raise HTTPException(
                status_code=status,
                detail=str(e)
            )
        
    def list_employees(self,db_session:Session, department : str = None, name :str = None, skip: int = 0, limit: int = 10):
        try:
            employee_data = db_session.query(Employee)
            # search by department
            if department:
                employee_data = employee_data.filter(Employee.department == department)

            #search by name
            if name:
                employee_data = employee_data.filter(Employee.name.ilike(f"%{name}%"))  # case-insensitive search

            return employee_data.offset(skip).limit(limit).all()
        
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
        
    def update_employee(self, id:int, request:EmployeeUpdateSchema, db_session:Session):
        try:
            employee_data = db_session.query(Employee).filter(Employee.id==id).first()

            if not employee_data:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=EMPLOYEE_NOT_FOUND
                )
            if request.email:
                existing_email = (
                    db_session.query(Employee).filter(Employee.email == request.email).first()
                )
                if existing_email:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=EMAIL_EXIST
                    )
                employee_data.email = request.email
            if request.name is not None:
                employee_data.name = request.name

            if request.age is not None:
                employee_data.age = request.age    
            
            if request.department is not None:
                employee_data.department = request.department
            db_session.commit()
            return {'message' : EMPLOYEE_UPDATED}
            
        except Exception as e :
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
        
    def delete_employee(self, id:int, db_session:Session):
        try:
            employee_data = db_session.query(Employee).filter(Employee.id == id).first()

            if not employee_data:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=EMPLOYEE_NOT_FOUND
                )
            db_session.delete(employee_data)
            db_session.commit()
            return {'message' : EMPLOYEE_DELETED}
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
    
    def export_employee_details(self, format:str, db_session:Session):
        try:
            # Fetch all employees
            employee_data: List[Employee] = db_session.query(Employee).all()

            if  not employee_data:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=NO_EMPLOYEE
                )
            if format == "json":
                # Serialize using Pydantic schema
                data = [EmployeeResponseSchema.model_validate(emp).model_dump() for emp in employee_data]
                return JSONResponse(content=data)
            
            elif format == "csv":
                output = io.StringIO()
                writer = csv.writer(output)
                writer.writerow(["id", "name", "email", "age", "department"])  # header
                for emp in employee_data:
                    schema = EmployeeResponseSchema.model_validate(emp)
                    writer.writerow([schema.id, schema.name, schema.email, schema.age, schema.department])
                output.seek(0)

                return StreamingResponse(
                    output,
                    media_type="text/csv",
                    headers={"Content-Disposition": "attachment; filename=employees.csv"}
                )

            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST, 
                    detail=INVALID_FORMAT
                    )
        except Exception as e:
                    raise HTTPException(
                        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        detail=str(e)
                    )
