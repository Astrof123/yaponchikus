from abc import ABC, abstractmethod
import uuid

from Src.Core.validator import validator


class abstract_model(ABC):
    """Базовый абстрактный класс для всех моделей приложения"""
    
    __id: str = ""

    @abstractmethod
    def __init__(self):
        """Инициализация абстрактной модели"""
        super().__init__()
        self.__id: str = str(uuid.uuid4())

    @property
    def id(self) -> str:
        """Идентификатор модели"""
        return self.__id
    
    @id.setter
    def id(self, value: str) -> str:
        """Установка идентификатора модели"""
        validator.validate(value, str)
        self.__id = value.strip()
                
    def __eq__(self, value: object) -> bool:
        """Сравнение моделей по идентификатору"""
        if not isinstance(value, abstract_model):
            return False
        return self.__id == value.id