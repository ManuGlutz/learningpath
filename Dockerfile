# Stage 1: Tailwind-CSS bauen (Standalone-CLI, Version muss zu tools/build-css.ps1
# und .github/workflows/ci.yml passen)
FROM alpine:3.21 AS assets

ARG TAILWIND_VERSION=4.3.2

# libstdc++/libgcc: Laufzeit-Abhängigkeiten des Tailwind-musl-Binaries
RUN apk add --no-cache curl libstdc++ libgcc \
    && curl -fsSL -o /usr/local/bin/tailwindcss \
       "https://github.com/tailwindlabs/tailwindcss/releases/download/v${TAILWIND_VERSION}/tailwindcss-linux-x64-musl" \
    && chmod +x /usr/local/bin/tailwindcss

WORKDIR /build
COPY tailwind/ tailwind/
COPY app/templates/ app/templates/
RUN tailwindcss -i tailwind/input.css -o /build/app.css --minify

# Stage 2: Applikations-Image
FROM python:3.14-slim

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY alembic/ alembic/
COPY alembic.ini .
COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

COPY --from=assets /build/app.css app/static/css/app.css

ENTRYPOINT ["/code/entrypoint.sh"]
CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
