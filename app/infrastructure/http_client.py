import httpx

class AsyncHTTPClient:
    def __init__(self):
        self.client = httpx.AsyncClient(
            timeout=30,
            headers={"User-Agent": "EliteMonitor/1.0"}
        )

    async def get(self, url, headers=None):
        return await self.client.get(url, headers=headers or {})

    async def close(self):
        await self.client.aclose()