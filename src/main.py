import uvicorn

from src import create_app
from src.config.logger import setup_logger
from src.config.settings import get_settings

settings = get_settings()
setup_logger()
app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host=settings.app.APP_HOST,
        port=settings.app.APP_PORT,
        reload=True
    )