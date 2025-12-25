from Src.Core.abstract_model import abstract_model
from Src.Core.validator import validator


class entity_model(abstract_model):
    """Базовый класс для всех сущностей, содержащих наименование"""
    
    __name: str = ""

    def __init__(self):
        """Инициализация базовой сущности"""
        super().__init__()

    @property
    def name(self) -> str:
        """Наименование сущности"""
        return self.__name
    
    @name.setter
    def name(self, value: str) -> str:
        """Установка наименования сущности"""
        validator.validate(value, str, 50, ">")
        self.__name = value.strip()

    @staticmethod
    def create(name: str) -> "entity_model":
        """
        Фабричный метод для создания экземпляра entity_model
        
        Args:
            name: Наименование сущности
            
        Returns:
            Экземпляр entity_model
        """
        item = entity_model()
        item.name = name
        return item