import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from app.utils.log_util import setup_logging

# Load environment variables from app/.env
load_dotenv(os.path.join(os.path.dirname(__file__), "app", ".env"))

# Import routers
from app.routes.auth import router as auth_router
from app.routes.admin import router as admin_router
from app.routes.employee import router as employee_router
from app.routes.user import router as user_router
from app.routes.company import router as company_router
from app.routes.task import router as task_router

setup_logging()
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="FastAPI Task Management System",
    description="Admin + Employee task manager with JWT authentication",
    version="1.0.0"
)

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(employee_router)
app.include_router(user_router)
app.include_router(company_router)
app.include_router(task_router)
