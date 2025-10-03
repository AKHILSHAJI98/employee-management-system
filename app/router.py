from fastapi import APIRouter
from fastapi import status
from schemas import EmployeeCreateSchema
from sqlalchemy.orm import Session
from services import EmployeeService
from fastapi import HTTPException
from fastapi import Depends
from database import get_db
from typing import Optional
from typing import List
from schemas import EmployeeUpdateSchema
from schemas import EmployeeResponseSchema

router = APIRouter(
    prefix='/employees',
    tags=['employees']
)

service = EmployeeService()

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_employee(
    request : EmployeeCreateSchema,
    db_session : Session = Depends(get_db)
):
    try:
        return service.create_employees(
            request=request,db_session=db_session
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    
@router.get('/', 
            status_code=status.HTTP_200_OK,
            response_model=List[EmployeeResponseSchema],
            )
def list_employees(
        db_session: Session = Depends(get_db),
        department: Optional[str] = None,
        name : Optional[str] = None,
        skip: int = 0,
        limit: int = 10
):
    try:
        return service.list_employees(db_session=db_session,department=department,name=name, skip=skip,limit=limit)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    
@router.put('/{id}', status_code=status.HTTP_200_OK)
def update_employee(
    id:int,
    request:EmployeeUpdateSchema,
    db_session: Session = Depends(get_db)
):
    try:
        return service.update_employee(
            id=id, request=request,db_session=db_session
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    

@router.delete('/{id}', status_code=status.HTTP_200_OK)
def delete_employee(
    id:int,
    db_session : Session = Depends(get_db)
):
    try:
        return service.delete_employee(
            id=id,db_session=db_session
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    
@router.get('/export', status_code=status.HTTP_200_OK)
def export_employee_details(format:str,db_session : Session = Depends(get_db)):
    try:
        return service.export_employee_details(
            format=format,db_session=db_session
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )