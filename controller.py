class TriangleController:
    """Контроллер бизнес-логики сквозного сценария."""

    def __init__(self, calculator, database, user_io, notifier):
        self.calculator = calculator
        self.database = database
        self.user_io = user_io
        self.notifier = notifier

    def process(self):
        # 1. Получаем данные от пользователя
        a, b, c = self.user_io.get_sides()

        # 2. Проверяем, есть ли запись в БД
        row = self.database.get(a, b, c)
        if row is not None:
            triangle_type, error = row
        else:
            # 3. Считаем и сохраняем
            triangle_type, error = self.calculator.check_triangle(a, b, c)
            self.database.add(a, b, c, triangle_type, error)

        # 4. Формируем строку-результат
        if error:
            result = f"Ошибка: {error}"
        else:
            result = f"Треугольник {triangle_type}"

        # 5. Отправляем во внешнюю зависимость
        self.notifier.send(result)

        return result