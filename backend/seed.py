import sys
import os

# Add the parent directory to sys.path so imports work when running from root
sys.path.insert(0, os.path.dirname(__file__))

from database import SessionLocal
from models.machine import Machine


def seed_machines():
    """Insert sample machine records if the table is empty."""
    session = SessionLocal()

    # Check if there's already data to avoid duplicates
    existing = session.query(Machine).first()
    if existing:
        print("Machines already exist. Skipping seed.")
        session.close()
        return

    # Sample machines
    machines = [
        Machine(id=1, name="Boiler-01", status="RUNNING", temperature=72.0),
        Machine(id=2, name="Pump-02", status="OFFLINE", temperature=0.0),
        Machine(id=3, name="Compressor-03", status="RUNNING", temperature=58.5),
    ]

    try:
        session.add_all(machines)
        session.commit()
        print(f"✅ Seeded {len(machines)} machines successfully.")
    except Exception as e:
        session.rollback()
        print(f"❌ Error seeding data: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    seed_machines()