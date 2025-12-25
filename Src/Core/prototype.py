from copy import deepcopy

from Src.Dtos.filter_dto import filter_dto
from Src.Core.validator import validator, argument_exception

# Прототип
class prototype():
    __data = []

    @property
    def data(self):
        return self.__data

    def __init__(self, data: list):
        validator.validate(data, list)
        self.__data = data

    # Клонирование прототипа
    def clone(self, data: list = None) -> "prototype":
        if data is None:
            inner_data = deepcopy(self.__data)
        else:
            inner_data = data

        return prototype(inner_data)

    # Универсальный фильтр
    @staticmethod
    def filter(data: list, filter: filter_dto) -> list:
        """
        Универсальный фильтр для списка объектов
        
        Args:
            data: Список объектов для фильтрации
            filter_dto: DTO с параметрами фильтрации
            
        Returns:
            Отфильтрованный список объектов
            
        Raises:
            ArgumentException: Если filter_dto не является экземпляром FilterDto
        """
        if len(data) == 0:
            return data
        
        validator.validate(filter, filter_dto)
        
        if not filter_dto.field_name or not filter.value:
            return data

        result = []
        for item in data:
            try:
                value = getattr(item, filter.field_name)
                if str(value).lower() == filter.value.lower():
                    result.append(item)
            except AttributeError:
                continue

        return result