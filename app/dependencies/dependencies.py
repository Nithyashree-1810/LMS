from app.core.db import SessionLocal
from app.repositories.student_repository import StudentRepository
from app.repositories.course_repository import CourseRepository
from app.repositories.enrollment_repository import EnrollmentRepository
from app.services.student_service import StudentService
from app.services.course_service import CourseService
from app.services.enrollment_service import EnrollmentService

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_student_service():
    return StudentService(StudentRepository())

def get_course_service():
    return CourseService(CourseRepository())

def get_enrollment_service():
    return EnrollmentService(
        EnrollmentRepository(),
        StudentRepository(),
        CourseRepository()
    )