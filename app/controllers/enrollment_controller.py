from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse
from app.dependencies.dependencies import get_db, get_enrollment_service

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("", response_model=EnrollmentResponse, status_code=201)
def enroll(enrollment: EnrollmentCreate,
           db: Session = Depends(get_db),
           service = Depends(get_enrollment_service)):
    return service.enroll(db, enrollment)

@router.get("", response_model=list[EnrollmentResponse])
def get_all_enrollments(db: Session = Depends(get_db),
                        service = Depends(get_enrollment_service)):
    return service.get_all(db)