import httpx
from config import settings

class SlackNotifier:

    async def send(self, message: str):
        if not settings.SLACK_WEBHOOK:
            return

        async with httpx.AsyncClient(timeout=10) as client:
            await client.post(
                settings.SLACK_WEBHOOK,
                json={"text": message}
            )