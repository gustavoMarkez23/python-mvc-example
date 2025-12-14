from src.models.sqlite.interfaces.pets_repository import DeletePetRepository
from src.controllers.interfaces.pet_deleter_controller import PetDeleterControllerInterface

class PetDeleterController(PetDeleterControllerInterface):
  def __init__(self, repository: DeletePetRepository) -> None:
    self.__repository = repository

  def delete(self, name: str) -> None:
    self.__repository.delete_pet(name)
