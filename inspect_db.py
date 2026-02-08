#!/usr/bin/env python3
"""Inspect Neon PostgreSQL database (tables and sample data). Requires DATABASE_URL in .env."""

import os
import sys
from pathlib import Path

# Load .env from backend if present
backend_dir = Path(__file__).parent / "backend"
env_file = backend_dir / ".env"
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

try:
    import psycopg2
    from urllib.parse import urlparse
except ImportError:
    print("Install psycopg2-binary: pip install psycopg2-binary")
    sys.exit(1)


def inspect_db():
    url = os.getenv("DATABASE_URL")
    if not url or not url.startswith("postgresql"):
        print("Set DATABASE_URL in backend/.env to your Neon PostgreSQL URL.")
        sys.exit(1)

    parsed = urlparse(url)
    try:
        conn = psycopg2.connect(
            host=parsed.hostname,
            port=parsed.port or 5432,
            database=parsed.path[1:].split("?")[0],
            user=parsed.username,
            password=parsed.password,
            sslmode="require",
        )
    except Exception as e:
        print(f"Connection error: {e}")
        sys.exit(1)

    try:
        cur = conn.cursor()

        print("--- Tables ---")
        cur.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name
        """)
        for (name,) in cur.fetchall():
            print(f"  {name}")
            cur.execute("""
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public' AND table_name = %s
                ORDER BY ordinal_position
            """, (name,))
            for col, dtype in cur.fetchall():
                print(f"    - {col}: {dtype}")

        print("\n--- Recent Tasks (sample) ---")
        cur.execute("SELECT id, title, position FROM task ORDER BY id DESC LIMIT 5")
        for row in cur.fetchall():
            print(f"  id={row[0]}, title={row[1]}, position={row[2]}")

    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    inspect_db()
