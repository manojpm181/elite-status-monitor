import asyncio
from app.observability.logging import get_logger

logger = get_logger(__name__)


class MonitoringEngine:
    def __init__(self, providers, interval=30):
        self.providers = providers
        self.interval = interval

    async def run(self):
        logger.info("Monitoring engine started")

        while True:
            try:
                await asyncio.gather(
                    *[p.check() for p in self.providers]
                )
            except Exception as e:
                logger.error(f"Engine error: {e}")

            await asyncio.sleep(self.interval)