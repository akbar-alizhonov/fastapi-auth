from dataclasses import dataclass

from fastapi import FastAPI, APIRouter


@dataclass(frozen=True)
class Routes:
    routes: tuple[APIRouter]

    def register_routes(self, app: FastAPI) -> None:
        for route in self.routes:
            app.include_router(route)
