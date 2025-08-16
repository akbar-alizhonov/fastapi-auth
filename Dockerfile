# Базовый слой с Python
FROM python:3.12-slim-bookworm AS base

# Добавим uv (новый быстрый менеджер пакетов)
FROM base AS uv-builder
COPY --from=ghcr.io/astral-sh/uv:0.4.9 /uv /usr/local/bin/uv
RUN chmod +x /usr/local/bin/uv

# Финальный образ
FROM base

# Копируем uv из builder
COPY --from=uv-builder /usr/local/bin/uv /usr/local/bin/uv

# Чтобы кэшировать сборку зависимостей
WORKDIR /app

# Сначала только lock-файлы
COPY uv.lock pyproject.toml /app/

# Ставим зависимости в виртуальное окружение
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev

# Теперь копируем весь проект
COPY . /app

# Пересинхронизируем зависимости (если появились новые пакеты в pyproject.toml)
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev

# Настройки окружения
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH="/app"

EXPOSE 8000

# Запуск через uvicorn
CMD ["uv", "run", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
