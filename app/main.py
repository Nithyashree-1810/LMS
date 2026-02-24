from fastapi import FastAPI
from app.controllers import student_controller, course_controller, enrollment_controller
from app.middleware.cors import add_cors_middleware
from app.core.db import engine
from app.models import student_model, course_model, enrollment_model

app = FastAPI(title="LMS API")

# Create tables
student_model.Base.metadata.create_all(bind=engine)
course_model.Base.metadata.create_all(bind=engine)
enrollment_model.Base.metadata.create_all(bind=engine)

# Middleware
add_cors_middleware(app)

# Routers
app.include_router(student_controller.router)
app.include_router(course_controller.router)
app.include_router(enrollment_controller.router)