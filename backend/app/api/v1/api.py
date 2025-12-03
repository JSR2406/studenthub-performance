from fastapi import APIRouter
from app.api.v1.endpoints import login, integrations, knowledge, planner, chat, assistant, dashboard, users

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(integrations.router, prefix="/integrations", tags=["integrations"])
api_router.include_router(knowledge.router, prefix="/knowledge", tags=["knowledge"])
api_router.include_router(planner.router, prefix="/planner", tags=["planner"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(assistant.router, prefix="/assistant", tags=["assistant"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
