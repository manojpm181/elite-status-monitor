from datetime import datetime
from tenacity import retry, wait_exponential, stop_after_attempt
from app.providers.base import StatusProvider
from app.infrastructure.http_client import AsyncHTTPClient
from app.infrastructure.state_store import InMemoryStateStore
from app.infrastructure.slack import SlackNotifier
from app.observability.logging import get_logger
logger = get_logger(__name__)
class OpenAIStatusProvider(StatusProvider):
    URL = "https://status.openai.com/api/v2/incidents.json"

    def __init__(self):
        self.client = AsyncHTTPClient()
        self.state = InMemoryStateStore()
        self.etag = None
        self.slack = SlackNotifier()

    @retry(wait=wait_exponential(min=2, max=20), stop=stop_after_attempt(3))
    async def fetch(self):
        headers = {}
        if self.etag:
            headers["If-None-Match"] = self.etag

        response = await self.client.get(self.URL, headers=headers)

        if response.status_code == 304:
            return None

        if "etag" in response.headers:
            self.etag = response.headers["etag"]

        return response.json()

    async def check(self):
        try:
            data = await self.fetch()
        except Exception as e:
            print("Network error:", e)
            return

        if not data:
            return

        incidents = [
            i for i in data.get("incidents", [])
            if i["status"] != "resolved"
        ]

        if not self.state.has_changed("openai", incidents):
            return

        for incident in incidents:
            msg = f"OpenAI Incident: {incident['name']} | {incident['status']}"
            logger.info(msg)
            await self.slack.send(msg)