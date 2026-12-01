#!/usr/bin/env python3
import httpx
import asyncio
import json

async def test():
    async with httpx.AsyncClient() as client:
        resp = await client.post('http://localhost:8000/api/v1/auth/login', json={'email':'testnew123@example.com','password':'TestPass123!'})
        token = resp.json()['access_token']
        headers = {'Authorization': f'Bearer {token}'}
        resp = await client.post('http://localhost:8000/api/v1/test-sessions', headers=headers, json={"question_count": 5, "time_limit_minutes": 10})
        print(resp.status_code)
        print(json.dumps(resp.json(), indent=2))

asyncio.run(test())