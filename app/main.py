from fastapi import FastAPI
from .routes import task_routes, file_routes

app = FastAPI(title="Task Management API with File Uploads")

# Include Routers
app.include_router(task_routes.router)
app.include_router(file_routes.router)
