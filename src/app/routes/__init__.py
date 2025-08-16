from src.app.routes.routes import Routes
from src.routes.auth import router as auth_router
from src.routes.role import router as role_router

__routes__ = Routes(
    routes=(
        auth_router,
        role_router,
    )
)