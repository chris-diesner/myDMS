from fastapi import APIRouter
from app.controllers import auth_controller, users_controller

api_router = APIRouter()
api_router.include_router(auth_controller.router)
api_router.include_router(users_controller.router)