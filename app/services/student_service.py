from app.models.student_model import Student

class StudentService:

    def __init__(self, repo):
        self.repo = repo

    def create_student(self, db, student_data):
        student = Student(**student_data.dict())
        return self.repo.create(db, student)

    def get_student(self, db, student_id):
        return self.repo.get_by_id(db, student_id)