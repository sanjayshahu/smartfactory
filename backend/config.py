import os


class Config:

    APP_NAME = "Smart Factory API"

    PORT = int(os.getenv("PORT", 5000))

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///factory.db"
    )

    ENV = os.getenv(
        "APP_ENV",
        "development"
    )