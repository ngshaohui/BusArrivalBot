# https://docs.astral.sh/uv/guides/integration/docker/#non-editable-installs
# adapted to copy source code and omit --no-install-project flag

# Install uv
FROM python:3.13-slim AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

# Change the working directory to the `app` directory
WORKDIR /app

# Install dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --no-dev --locked --no-editable

# Copy the project into the intermediate image
ADD src /app/src
ADD pyproject.toml /app/pyproject.toml
ADD uv.lock /app/uv.lock

# Sync the project
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev --locked --no-editable

FROM python:3.13-slim

RUN useradd --system --user-group app

# Copy the environment, but not the source code
COPY --from=builder --chown=app:app /app/ /app/

ENV PATH="/app/.venv/bin:$PATH"
ENV VIRTUAL_ENV="/app/.venv"

WORKDIR /app
USER app

# Initialize DB
RUN python /app/src/storage/initialize.py

CMD ["python", "/app/src/bot.py"]