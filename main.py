import asyncio
import signal
import sys

from config import settings
from app.core.engine import MonitoringEngine
from app.providers.openai import OpenAIStatusProvider
from app.observability.logging import get_logger

from prometheus_client import start_http_server

logger = get_logger()


async def shutdown(signal_name, engine):
    logger.info(f"Received exit signal {signal_name}...")
    await engine.stop()
    logger.info("Shutdown complete")
    sys.exit(0)


async def main():
    # Start Prometheus metrics
    start_http_server(8000)
    logger.info("Metrics server running on port 8000")

    providers = [OpenAIStatusProvider()]
    engine = MonitoringEngine(providers, interval=settings.INTERVAL)

    loop = asyncio.get_running_loop()

    # Graceful shutdown signals (production-grade)
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(
            sig,
            lambda s=sig: asyncio.create_task(shutdown(s.name, engine))
        )

    logger.info("Starting Elite Monitoring Engine...")
    await engine.run()


if __name__ == "__main__":
    asyncio.run(main())