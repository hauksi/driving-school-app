# syntax=docker/dockerfile:1
#
# Ökupróf – driving-school-app, single container.
#
# Builds the React + Vite frontend, then runs the FastAPI backend, which
# serves both the API (/api/v1/...) and the built frontend on port 8000.
# The SQLite database lives in /data, so mount a volume there to keep users
# and progress. On first start (no database yet) it is seeded in Icelandic.
# Build context is the repository root.
#
#   docker build -t <user>/driving-school-app:latest .

# ---------- frontend build stage ----------
FROM node:20-alpine AS frontend
WORKDIR /app

# Install dependencies first so Docker can cache this layer.
COPY src/frontend/package.json src/frontend/package-lock.json ./
RUN npm ci

COPY src/frontend/ ./
RUN npm run build

# ---------- runtime stage ----------
FROM python:3.12-slim

ARG GIT_REVISION=unknown
ARG APP_VERSION=unknown
LABEL org.opencontainers.image.title="driving-school-app" \
      org.opencontainers.image.description="Icelandic driving-theory practice app (frontend + API)" \
      org.opencontainers.image.source="https://github.com/hauksi/driving-school-app" \
      org.opencontainers.image.revision="${GIT_REVISION}" \
      org.opencontainers.image.version="${APP_VERSION}" \
      org.opencontainers.image.licenses="MIT"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBUG=false \
    DATABASE_URL=sqlite+aiosqlite:////data/driving_theory.db \
    STATIC_DIR=/app/static \
    SEED_LANGUAGE=is \
    SEED_DEMO_USER=false

WORKDIR /app

COPY src/backend/requirements.txt src/backend/requirements.txt
RUN pip install --no-cache-dir -r src/backend/requirements.txt

# seed.py reads ../../data and ../driving-db relative to itself, so keep the
# repository layout.
COPY data/ data/
COPY src/driving-db/ src/driving-db/
COPY src/backend/ src/backend/
COPY --from=frontend /app/dist /app/static
COPY docker/entrypoint.sh /usr/local/bin/entrypoint.sh

RUN chmod +x /usr/local/bin/entrypoint.sh \
    && useradd --system --uid 10001 --home /app app \
    && mkdir -p /data && chown app:app /data

USER app
WORKDIR /app/src/backend
VOLUME ["/data"]
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)" || exit 1

ENTRYPOINT ["entrypoint.sh"]
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips", "*"]
