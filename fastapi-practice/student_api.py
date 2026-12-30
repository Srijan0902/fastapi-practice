from fastapi import FastAPI
from student_routes import router

app = FastAPI()
app.include_router(router)