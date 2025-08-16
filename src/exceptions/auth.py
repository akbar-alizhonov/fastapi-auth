from fastapi import status

from src.exceptions.base import BaseHTTPException


class InvalidCredentials(BaseHTTPException):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "Неправильная почта или пароль"


class CredentialsException(BaseHTTPException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Не могу провалидировать токен"


class TokenExpiredException(BaseHTTPException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Токен истек"