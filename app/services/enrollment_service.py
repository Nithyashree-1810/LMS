from fastapi import HTTPException
from app.models.enrollment_model import Enrollment

class EnrollmentService:

    def __init__(self, repo, student_repo, course_repo):
        self.repo = repo
        self.student_repo = student_repo
        self.course_repo = course_repo

    def enroll(self, db, enrollment_data):

        student = self.student_repo.get_by_id(db, enrollment_data.student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")

        course = self.course_repo.get_by_id(db, enrollment_data.course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        existing = self.repo.get_existing(
            db, enrollment_data.student_id, enrollment_data.course_id
        )

        if existing:
            raise HTTPException(status_code=400, detail="Already enrolled")

        enrollment = Enrollment(**enrollment_data.dict())
        return self.repo.create(db, enrollment)

    def get_all(self, db):
        return self.repo.get_all(db)