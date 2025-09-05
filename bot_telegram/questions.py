from database.table import update_quiz_index, get_quiz_index, update_quiz_result, get_quiz_result
import keyboards as kb

# Структура квиза
quiz_data = [
    {
        'question': 'Что такое Python?',
        'options': ['Язык программирования', 'Тип данных', 'Музыкальный инструмент', 'Змея на английском'],
        'correct_option': 0
    },
    {
        'question': 'Какой тип данных используется для хранения целых чисел?',
        'options': ['int', 'float', 'str', 'natural'],
        'correct_option': 0
    },
    # Добавьте другие вопросы
    {
        'question': 'Какой синтаксис используется для определения функции в Python?',
        'options': ['fun', 'def', 'function', 'define'],
        'correct_option': 1
    },
    {
        'question': 'Как закомментировать одну строку в Python?',
        'options': ['// Это комментарий', '/* Это комментарий */', '# Это комментарий'],
        'correct_option': 2
    },
    {
        'question': 'Как преобразовать строку в нижний регистр в Python?',
        'options': ['string.upper()', 'string.lower()', 'string.capitalize()', 'string.swapcase()'],
        'correct_option': 1
    },  
    {
        'question': 'Какой оператор используется для возведения в степень в Python?',
        'options': ['^', '%', '//', '**'],
        'correct_option': 3
    }, 
    {
        'question': 'Какой модуль используется для работы с датами и временем в Python?',
        'options': ['math', 'random', 'datetime', 'os'],
        'correct_option': 2
    },
    {
        'question': 'Какая функция используется для поиска максимального значения в списке на Python?',
        'options': ['min()', 'max()', 'sum()', 'len()'],
        'correct_option': 1
    },
    {
        'question': 'Как преобразовать строку в целое число в Python?',
        'options': ['str()', 'float()', 'int()', 'bool()'],
        'correct_option': 1
    },
    {
        'question': 'Как удалить элемент из списка в Python?',
        'options': ['list.remove(element)', 'list.delete(element)', 'list.pop(element)', 'list.clear(element)'],
        'correct_option': 0
    },                                   
]

async def new_quiz(message):
    # получаем id пользователя, отправившего сообщение
    user_id = message.from_user.id
    # сбрасываем значение текущего индекса вопроса квиза в 0
    current_question_index = 0
    result = 0
    await update_quiz_index(user_id, current_question_index)
    await update_quiz_result(user_id, result)

    # запрашиваем новый вопрос для квиза
    await get_question(message, user_id)


async def get_question(message, user_id):
    # Запрашиваем из базы текущий индекс для вопроса
    current_question_index = await get_quiz_index(user_id)
    # Получаем список вариантов ответа для текущего вопроса
    opts = quiz_data[current_question_index]['options']

    # Функция генерации кнопок для текущего вопроса квиза
    # В качестве аргументов передаем варианты ответов и значение правильного ответа (не индекс!)
    # Отправляем в чат сообщение с вопросом, прикрепляем сгенерированные кнопки
    await message.answer(f"{quiz_data[current_question_index]['question']}", reply_markup=await kb.generate_options_keyboard(opts))