from fastapi import FastAPI

from src.app.routes import __routes__
from src.app.middlewares import __middleware__


class Server:
    __app: FastAPI

    def __init__(self):
        self.__app = FastAPI()
        self.register_middlewares()
        self.register_routes()

    def get_app(self):
        return self.__app

    def register_routes(self):
        __routes__.register_routes(self.__app)

    def register_middlewares(self):
        __middleware__.register_middleware(self.__app)