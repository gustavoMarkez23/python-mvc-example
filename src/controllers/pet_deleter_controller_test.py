from .pet_deleter_controller import PetDeleterController

class MockPetsRepository:
  def delete_pet(self):
    pass

def test_delete_pet(mocker):
  mock_repository = mocker.Mock()
  controller = PetDeleterController(mock_repository)
  controller.delete("amiguinho")

  mock_repository.delete_pet.assert_called_once_with("amiguinho")
