# syntax=docker/dockerfile:1
#
# Ökupróf – driving-school-app frontend image.
#
# Builds the React + Vite PWA under src/frontend/ and serves the static
# production bundle with nginx, forwarding /api/ to the backend image
# (Dockerfile.api). Build context is the repository root.
#
#   docker build -t <user>/driving-school-app:<version> -t <user>/driving-school-app:latest .

# ---------- build stage ----------
FROM node:20-alpine AS builder
WORKDIR /app

# Install dependencies first so Docker can cache this layer.
COPY src/frontend/package.json src/frontend/package-lock.json ./
RUN npm ci

# Copy the rest of the frontend and build the production bundle.
COPY src/frontend/ ./
RUN npm run build

# ---------- runtime stage ----------
FROM nginx:1.27-alpine

ARG GIT_REVISION=unknown
ARG APP_VERSION=unknown
LABEL org.opencontainers.image.title="driving-school-app" \
      org.opencontainers.image.description="Icelandic driving-theory practice PWA (frontend)" \
      org.opencontainers.image.source="https://github.com/hauksi/driving-school-app" \
      org.opencontainers.image.revision="${GIT_REVISION}" \
      org.opencontainers.image.version="${APP_VERSION}" \
      org.opencontainers.image.licenses="MIT"

# nginx.conf is a template: ${API_UPSTREAM} is the backend's host:port
# (the "api" service in docker-compose, 127.0.0.1:8000 in a podman pod).
ENV API_UPSTREAM=api:8000 \
    NGINX_ENTRYPOINT_LOCAL_RESOLVERS=1
COPY nginx.conf /etc/nginx/templates/default.conf.template
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -qO- http://127.0.0.1/ >/dev/null 2>&1 || exit 1

CMD ["nginx", "-g", "daemon off;"]
