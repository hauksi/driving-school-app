from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import sys
sys.path.insert(0, '/opt/data/home/git/driving-school-app/src/backend')

import asyncio
from auth import authenticate_user
from database import get_async_session

async def test():
    async for session in get_async_session():
        user = await authenticate_user(session, 'admin@example.com', 'admin123')
        print(f'Admin login: {user.email if user else "FAILED"}')
        user = await authenticate_user(session, 'demo@example.com', 'demo123')
        print(f'Demo login: {user.email if user else "FAILED"}')
        break

asyncio.run(test())