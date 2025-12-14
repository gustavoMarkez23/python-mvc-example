from src.models.sqlite.interfaces.pets_repository import DeletePetRepository

class PetDeleterController:
  def __init__(self, repository: DeletePetRepository) -> None:
    self.__repository = repository

  def delete(self, name: str) -> None:
    self.__repository.delete_pet(name)
