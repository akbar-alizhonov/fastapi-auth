from dataclasses import dataclass

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware


@dataclass(frozen=True)
class Middleware:
    middlewares: tuple

    def register_middleware(self, app: FastAPI) -> None:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
            allow_headers=[
                "Content-Type",
                "Authorization",
                "Access-Control-Request-Headers",
                "Set-Cookie",
                "Access-Control-Request-Origins"
            ],
        )

        for middleware in self.middlewares:
            app.add_middleware(middleware)