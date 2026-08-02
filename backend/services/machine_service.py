from repositories.machine_repository import MachineRepository

class MachineService:

    def __init__(self, repository=None):

        self.repository = repository or MachineRepository()

    def get_all(self):

        machines = self.repository.find_all()

        return machines