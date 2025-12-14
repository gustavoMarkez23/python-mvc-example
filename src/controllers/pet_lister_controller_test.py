from src.models.sqlite.entities.pets import PetsTable
from .pet_lister_controller import PetListerController

class MockPetsRepository:
  def list_pets(self):
    return [
      PetsTable(name="Fluffy", type="Cat", id=4),
      PetsTable(name="Buddy", type="Dog", id=47),
    ]

def test_list_pets():
  controller = PetListerController(MockPetsRepository())
  response = controller.list()

  expected_response = {
    "data": {
      "type": "Pets",
      "count": 2,
      "attributes": [
        { "name": "Fluffy", "id": 4, "type": "Cat" },
        { "name": "Buddy", "id": 47, "type": "Dog" }
      ]
    }
  }

  assert response == expected_response
