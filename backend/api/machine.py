from services.machine_service import MachineService
from utils.logger import logger

service = MachineService()

def get_machines():
    logger.info("GET /machines called")
    machines = service.get_all()
    return [machine.to_dict() for machine in machines]