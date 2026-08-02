from models.machine import Machine
from database import SessionLocal


class MachineRepository:
    def find_all(self):
        session = SessionLocal()
        try:
            machines = session.query(Machine).all()
            return machines
        finally:
            session.close()