import unittest
from Src.Models.student_model import student_model
from Src.Models.faculty_model import faculty_model
from Src.Models.university_model import university_model
from Src.Core.prototype import prototype
from Src.Dtos.filter_dto import filter_dto


class test_prototype_pattern(unittest.TestCase):
    """Тесты для шаблона Прототип"""
    
    def setUp(self):
        """Подготовка тестовых данных"""
        self.university = university_model("Тестовый Университет", "Москва", 1990, 5)
        self.faculty = faculty_model("Тестовый Факультет", "Декан Тест", "Корпус 1", 100)
        self.student = student_model("Тест Студент", self.faculty.id, self.university.id, 20, 3)
        
    def test_should_create_valid_student_model_when_all_parameters_are_correct(self):
        """Ожидается создание валидной модели студента при корректных параметрах"""
        # Act
        student = student_model("Иван Иванов", "faculty_123", "univ_456", 20, 3)
        
        # Assert
        self.assertEqual(student.name, "Иван Иванов")
        self.assertEqual(student.age, 20)
        self.assertEqual(student.course, 3)
        
    def test_should_raise_exception_when_student_age_is_invalid(self):
        """Ожидается исключение при некорректном возрасте студента"""
        # Act & Assert
        with self.assertRaises(Exception):
            student_model("Иван Иванов", "faculty_123", "univ_456", 11, 3)
            
    def test_should_clone_prototype_successfully_when_clone_method_called(self):
        """Ожидается успешное клонирование прототипа при вызове метода clone"""
        # Arrange
        proto = prototype([self.student, self.faculty])
        
        # Act
        cloned_prototype = proto.clone()
        
        # Assert
        self.assertIsNot(proto, cloned_prototype)
        self.assertEqual(len(proto.data), len(cloned_prototype.data))
        
    def test_should_filter_models_correctly_when_filter_applied(self):
        """Ожидается корректная фильтрация моделей при применении фильтра"""
        # Arrange
        student1 = student_model("Иван", "fac1", "univ1", 20, 3)
        student2 = student_model("Мария", "fac1", "univ1", 22, 4)
        proto = prototype([student1, student2])
        
        filter = filter_dto()
        filter.field_name = "age"
        filter.value = "20"
        
        # Act
        filtered = prototype.filter(proto.data, filter)
        
        # Assert
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].name, "Иван")



if __name__ == '__main__':
    unittest.main()