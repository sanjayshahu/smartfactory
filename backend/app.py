import logging
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
logging.basicConfig(level=logging.LOG_LEVEL)

from database import Base, engine

# 1. Try importing the model and see if it works
logger.info("Attempting to import Machine model...")
try:
    from models.machine import Machine
    logger.info("✅ Machine model imported successfully.")
except Exception as e:
    logger.info(f"❌ Failed to import model: {e}")
    raise

# 2. Check what tables are registered with Base BEFORE creating them
logger.info("Tables registered before create_all:", list(Base.metadata.tables.keys()))

# 3. Create tables
logger.info("Creating tables...")
Base.metadata.create_all(engine)
logger.info("✅ create_all() finished.")

# Check again after creation
logger.info("Tables in metadata after create_all:", list(Base.metadata.tables.keys()))

import connexion

app = connexion.FlaskApp(__name__, specification_dir=".")
app.add_api("openapi.yaml", options={"swagger_ui": True, "swagger_url": "/ui"})

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000)