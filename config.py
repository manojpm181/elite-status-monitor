import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    INTERVAL = int(os.getenv("CHECK_INTERVAL", 30))
    SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK_URL", "")

settings = Settings()