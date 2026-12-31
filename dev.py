"""Runs the page and the API on this computer: uv run dev.py"""

import sys

import uvicorn
from fastapi.staticfiles import StaticFiles

sys.path.insert(0, "src")

from app import app  # noqa: E402

app.mount("/", StaticFiles(directory="site/public", html=True))

if __name__ == "__main__":
    uvicorn.run(app, port=int(sys.argv[1]) if len(sys.argv) > 1 else 8000)
