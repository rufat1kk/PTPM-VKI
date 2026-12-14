class TriangleCalculator:
    """Класс вычислений: определяет тип треугольника по трём сторонам."""

    def check_triangle(self, a, b, c):
        # Возвращает (тип_треугольника, сообщение_об_ошибке)
        if a <= 0 or b <= 0 or c <= 0:
            return None, "Стороны должны быть положительными"
        if a + b <= c or a + c <= b or b + c <= a:
            return None, "Треугольник с такими сторонами не существует"

        if a == b == c:
            return "равносторонний", None
        elif a == b or b == c or a == c:
            return "равнобедренный", None
        else:
            return "разносторонний", None