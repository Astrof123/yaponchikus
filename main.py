from flask import Flask, request, jsonify
from Src.Models.student_model import student_model
from Src.Models.faculty_model import faculty_model
from Src.Models.university_model import university_model
from Src.Dtos.filter_dto import filter_dto
from Src.Core.validator import argument_exception
from Src.Core.prototype import prototype


app = Flask(__name__)


def create_test_prototype() -> prototype:
    """
    Создание прототипа с тестовыми данными
    
    Returns:
        prototype с тестовыми данными
    """
    
    
    # Создаем университеты
    university_1 = university_model("МГУ", "Москва", 1755, 15)
    university_2 = university_model("СПбГУ", "Санкт-Петербург", 1724, 12)
    university_3 = university_model("НГУ", "Новосибирск", 1959, 8)
    
    # Создаем факультеты
    faculty_1 = faculty_model("Мехмат", "Иванов И.И.", "Главный корпус", 500)
    faculty_2 = faculty_model("Филфак", "Петрова А.С.", "Корпус Б", 300)
    faculty_3 = faculty_model("Физфак", "Сидоров В.П.", "Корпус В", 400)
    
    # Создаем студентов
    student_1 = student_model("Сергей Смирнов", faculty_1.id, university_1.id, 20, 3)
    student_2 = student_model("Мария Иванова", faculty_2.id, university_1.id, 19, 2)
    student_3 = student_model("Дмитрий Петров", faculty_3.id, university_2.id, 21, 4)
    student_4 = student_model("Анна Сидорова", faculty_1.id, university_3.id, 22, 5)
    student_5 = student_model("Сергей Смирнов", faculty_2.id, university_1.id, 23, 4)
    
    # Добавляем все модели в прототип
    models = [
        university_1, university_2, university_3,
        faculty_1, faculty_2, faculty_3,
        student_1, student_2, student_3, student_4, student_5
    ]
    
    proto = prototype(models)

    return proto


# Глобальный прототип с тестовыми данными
models_prototype = create_test_prototype()


@app.route('/api/filter', methods=['GET'])
def filter_models():
    """
    GET endpoint для фильтрации моделей через прототип
    
    Query Parameters:
        field_name: Поле для фильтрации (например, 'name', 'age', 'city')
        value: Значение для фильтрации
        model_type: Тип модели для фильтрации (опционально)
        
    Returns:
        JSON с отфильтрованными результатами
    """
    try:
        # Получаем параметры запроса
        field_name = request.args.get('field_name', '')
        value = request.args.get('value', '')
        model_type = request.args.get('model_type', None)
        
        if not field_name or not value:
            return jsonify({
                'error': 'Не указаны обязательные параметры field_name и value'
            }), 400
        
        # Создаем DTO для фильтра
        filter = filter_dto()
        filter.field_name = field_name
        filter.value = value
        
        # Клонируем прототип для работы с копией данных
        cloned_prototype = models_prototype.clone()
        
        # Фильтруем данные
        filtered_data = prototype.filter(cloned_prototype.data, filter)
        
        # Если указан тип модели, дополнительно фильтруем по типу
        if model_type:
            filtered_data = [
                item for item in filtered_data 
                if item.__class__.__name__ == model_type
            ]
        
        # Преобразуем результат в словари
        result = []
        for item in filtered_data:
            item_dict = {'id': item.id, 'model_type': item.__class__.__name__}
            
            # Получаем все свойства модели
            for attr_name in dir(item):
                if not attr_name.startswith('_'):
                    attr = getattr(item.__class__, attr_name, None)
                    if isinstance(attr, property):
                        try:
                            item_dict[attr_name] = getattr(item, attr_name)
                        except Exception:
                            item_dict[attr_name] = None
            result.append(item_dict)
        
        return jsonify({
            'count': len(result),
            'filters_applied': {
                'field_name': field_name,
                'value': value,
                'model_type': model_type
            },
            'results': result
        })
    
    except argument_exception as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Внутренняя ошибка сервера: {str(e)}'}), 500


@app.route('/api/models', methods=['GET'])
def get_all_models():
    """
    GET endpoint для получения всех моделей сгруппированных по типу
    
    Returns:
        JSON с моделями, сгруппированными по типу
    """
    try:
        # Клонируем прототип для безопасности
        cloned_prototype = models_prototype.clone()
        
        # Группируем модели по типу
        models_by_type = {}
        for model in cloned_prototype.data:
            model_type = model.__class__.__name__
            if model_type not in models_by_type:
                models_by_type[model_type] = []
            
            model_dict = {'id': model.id, 'name': model.name}
            models_by_type[model_type].append(model_dict)
        
        return jsonify({
            'total_count': len(cloned_prototype.data),
            'models_by_type': models_by_type
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500




@app.route('/api/health', methods=['GET'])
def health_check():
    """
    GET endpoint для проверки работоспособности API
    
    Returns:
        JSON со статусом сервиса
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Prototype Pattern API',
        'version': '1.0.0'
    })


if __name__ == '__main__':
    app.run(debug=True, port=8080)