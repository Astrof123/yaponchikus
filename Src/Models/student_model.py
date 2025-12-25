from Src.Core.entity_model import entity_model
from Src.Core.validator import validator, argument_exception


class student_model(entity_model):
    """Модель студента образовательного учреждения"""
    
    __faculty_id: str = ""
    __university_id: str = ""
    __age: int = 0
    __course: int = 1

    def __init__(self, name: str, faculty_id: str, university_id: str, age: int, course: int):
        """
        Инициализация модели студента
        
        Args:
            name: Имя студента
            faculty_id: Идентификатор факультета
            university_id: Идентификатор университета
            age: Возраст студента
            course: Курс обучения
        """
        super().__init__()
        self.name = name
        self.faculty_id = faculty_id
        self.university_id = university_id
        self.age = age
        self.course = course

    @property
    def faculty_id(self) -> str:
        """Идентификатор факультета"""
        return self.__faculty_id
    
    @faculty_id.setter
    def faculty_id(self, value: str):
        """Установка идентификатора факультета"""
        validator.validate(value, str, 50, ">")
        self.__faculty_id = value.strip()

    @property
    def university_id(self) -> str:
        """Идентификатор университета"""
        return self.__university_id
    
    @university_id.setter
    def university_id(self, value: str):
        """Установка идентификатора университета"""
        validator.validate(value, str, 50, ">")
        self.__university_id = value.strip()

    @property
    def age(self) -> int:
        """Возраст студента"""
        return self.__age
    
    @age.setter
    def age(self, value: int):
        """Установка возраста студента"""
        validator.validate(value, int)
        if value < 12 or value > 100:
            raise argument_exception("Возраст должен быть от 12 до 100 лет")
        self.__age = value

    @property
    def course(self) -> int:
        """Курс обучения"""
        return self.__course
    
    @course.setter
    def course(self, value: int):
        """Установка курса обучения"""
        validator.validate(value, int)
        if value < 1 or value > 6:
            raise argument_exception("Курс должен быть от 1 до 6")
        self.__course = value