from Src.Core.entity_model import entity_model
from Src.Core.abstract_model import abstract_model
from Src.Core.validator import argument_exception


class common:
    """Класс с общими статическими методами"""

    @staticmethod
    def get_models() -> list:
        """
        Получить список наименований всех моделей
        
        Returns:
            Список имен классов моделей
        """
        result = []
        for inheritor in entity_model.__subclasses__():
            result.append(inheritor.__name__)
        return result    

    @staticmethod
    def get_fields(source, is_common: bool = False) -> list:
        """
        Получить полный список полей любой модели
        
        Args:
            source: Экземпляр модели
            is_common: Если True - исключить из списка словари и списки
            
        Returns:
            Список имен полей
            
        Raises:
            ArgumentException: Если source равен None
        """
        if source is None:
            raise argument_exception("Некорректно переданы аргументы!")

        items = list(filter(lambda x: not x.startswith("_"), dir(source))) 
        result = []

        for item in items:
            attribute = getattr(source.__class__, item)
            if isinstance(attribute, property):
                value = getattr(source, item)

                # Флаг. Только простые типы и модели включать
                if is_common and (isinstance(value, dict) or isinstance(value, list)):
                    continue

                result.append(item)

        return result