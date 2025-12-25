from Src.Core.entity_model import entity_model
from Src.Core.validator import validator, argument_exception


class faculty_model(entity_model):
    """Модель факультета университета"""
    
    __dean: str = ""
    __building: str = ""
    __student_count: int = 0

    def __init__(self, name: str, dean: str, building: str, student_count: int):
        """
        Инициализация модели факультета
        
        Args:
            name: Название факультета
            dean: ФИО декана
            building: Корпус факультета
            student_count: Количество студентов
        """
        super().__init__()
        self.name = name
        self.dean = dean
        self.building = building
        self.student_count = student_count

    @property
    def dean(self) -> str:
        """ФИО декана факультета"""
        return self.__dean
    
    @dean.setter
    def dean(self, value: str):
        """Установка ФИО декана факультета"""
        validator.validate(value, str, 100, ">")
        self.__dean = value.strip()

    @property
    def building(self) -> str:
        """Корпус факультета"""
        return self.__building
    
    @building.setter
    def building(self, value: str):
        """Установка корпуса факультета"""
        validator.validate(value, str, 50, ">")
        self.__building = value.strip()

    @property
    def student_count(self) -> int:
        """Количество студентов на факультете"""
        return self.__student_count
    
    @student_count.setter
    def student_count(self, value: int):
        """Установка количества студентов"""
        validator.validate(value, int)
        if value < 0:
            raise argument_exception("Количество студентов не может быть отрицательным")
        self.__student_count = value