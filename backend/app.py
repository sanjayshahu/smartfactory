import logging
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
logging.basicConfig(level=logging.DEBUG)

from database import Base, engine

# 1. Try importing the model and see if it works
print("Attempting to import Machine model...")
try:
    from models.machine import Machine
    print("✅ Machine model imported successfully.")
except Exception as e:
    print(f"❌ Failed to import model: {e}")
    raise

# 2. Check what tables are registered with Base BEFORE creating them
print("Tables registered before create_all:", list(Base.metadata.tables.keys()))

# 3. Create tables
print("Creating tables...")
Base.metadata.create_all(engine)
print("✅ create_all() finished.")

# Check again after creation
print("Tables in metadata after create_all:", list(Base.metadata.tables.keys()))

import connexion

app = connexion.FlaskApp(__name__, specification_dir=".")
app.add_api("openapi.yaml", options={"swagger_ui": True, "swagger_url": "/ui"})

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000)