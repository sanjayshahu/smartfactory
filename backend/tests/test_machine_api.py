from services.machine_service import MachineService

def test_get_all():

    service = MachineService(FakeRepository())

    result = service.get_all()

    assert len(result) == 1

    assert result[0].name == "Machine"
    # // also use enum
#     MachineStatus.RUNNING
# #     //also add for
# #     Machine(
# #     status="OFFLINE"
# )

# def test_find_all():

#     repository = MachineRepository()

#     result = repository.find_all()

#     assert isinstance(result, list)