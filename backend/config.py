import os

class Config:
    APP_NAME = "Smart Factory API"

    PORT = int(os.getenv("PORT", 5000))

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")