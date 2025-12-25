from Src.Core.entity_model import entity_model
from Src.Core.validator import validator, argument_exception


class university_model(entity_model):
    """Модель университета"""
    
    __city: str = ""
    __foundation_year: int = 0
    __faculty_count: int = 0

    def __init__(self, name: str, city: str, foundation_year: int, faculty_count: int):
        """
        Инициализация модели университета
        
        Args:
            name: Название университета
            city: Город расположения
            foundation_year: Год основания
            faculty_count: Количество факультетов
        """
        super().__init__()
        self.name = name
        self.city = city
        self.foundation_year = foundation_year
        self.faculty_count = faculty_count

    @property
    def city(self) -> str:
        """Город расположения университета"""
        return self.__city
    
    @city.setter
    def city(self, value: str):
        """Установка города расположения"""
        validator.validate(value, str, 100, ">")
        self.__city = value.strip()

    @property
    def foundation_year(self) -> int:
        """Год основания университета"""
        return self.__foundation_year
    
    @foundation_year.setter
    def foundation_year(self, value: int):
        """Установка года основания"""
        validator.validate(value, int)
        if value < 1000 or value > 2100:
            raise argument_exception("Год основания должен быть между 1000 и 2100")
        self.__foundation_year = value

    @property
    def faculty_count(self) -> int:
        """Количество факультетов в университете"""
        return self.__faculty_count
    
    @faculty_count.setter
    def faculty_count(self, value: int):
        """Установка количества факультетов"""
        validator.validate(value, int)
        if value < 0:
            raise argument_exception("Количество факультетов не может быть отрицательным")
        self.__faculty_count = value