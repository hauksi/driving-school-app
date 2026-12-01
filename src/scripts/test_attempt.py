#!/usr/bin/env python3
import httpx
import asyncio

async def test():
    async with httpx.AsyncClient() as client:
        # Login
        resp = await client.post("http://localhost:8000/api/v1/auth/login", json={
            "email": "testnew123@example.com",
            "password": "TestPass123!"
        })
        token = resp.json()["access_token"]
        print(f"Login status: {resp.status_code}")
        
        # Submit attempt
        headers = {"Authorization": f"Bearer {token}"}
        resp = await client.post("http://localhost:8000/api/v1/attempts", headers=headers, json={
            "question_id": 1,
            "answer": False
        })
        print(f"Attempt status: {resp.status_code}")
        print(f"Response: {resp.text}")

asyncio.run(test())