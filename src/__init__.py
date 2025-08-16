from src.models.user import User
from src.models.role import RbRoles, RbBusinessElements, AccessRolesRulesSettings
from fastapi import FastAPI

from src.app.server import Server


def create_app() -> FastAPI:
    return Server().get_app()