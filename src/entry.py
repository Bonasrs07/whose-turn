"""Where Cloudflare enters. Everything else is plain Python."""

from workers import asgi

from app import app

app.openapi()  # build the API description now, while deploying, and not in the first request

Default = asgi.entrypoint(app)
