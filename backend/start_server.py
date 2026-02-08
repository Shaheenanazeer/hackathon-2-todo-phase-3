#!/usr/bin/env python3
import sys
import os
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

import uvicorn

# Render and other hosts set PORT; default 8000 for local
PORT = int(os.environ.get("PORT", "8000"))
RELOAD = os.environ.get("ENV", "development") == "development"

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=PORT,
        reload=RELOAD,
        reload_dirs=["src"] if RELOAD else None,
    )