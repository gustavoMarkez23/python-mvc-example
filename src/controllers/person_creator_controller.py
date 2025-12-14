from src.models.sqlite.interfaces.people_repository import CreatePeopleRepository

class PersonCreatorController:
  def __init__(self, people_repository: CreatePeopleRepository):
    self.__people_repository = people_repository
    self.__people_repository.insert_person()
