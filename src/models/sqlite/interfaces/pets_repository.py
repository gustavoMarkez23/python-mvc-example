from abc import ABC, abstractmethod
from typing import List
from src.models.sqlite.entities.pets import PetsTable

class ListPetsRepository(ABC):
  @abstractmethod
  def list_pets(self) -> List[PetsTable]:
    pass

class DeletePetRepository(ABC):
  @abstractmethod
  def delete_pet(self, name: str) -> None:
    pass
