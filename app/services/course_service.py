from app.models.course_model import Course

class CourseService:

    def __init__(self, repo):
        self.repo = repo

    def create_course(self, db, course_data):
        course = Course(**course_data.dict())
        return self.repo.create(db, course)

    def get_course(self, db, course_id):
        return self.repo.get_by_id(db, course_id)

    def list_courses(self, db):
        return self.repo.get_all(db)