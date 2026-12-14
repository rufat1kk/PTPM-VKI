from abc import ABC, abstractmethod


class UserIO(ABC):
    """Интерфейс взаимодействия с пользователем."""

    @abstractmethod
    def get_sides(self):
        """Возвращает кортеж (a, b, c)."""
        ...


class ConsoleUserIO(UserIO):
    """Реальная реализация через input()."""

    def get_sides(self):
        a = float(input("Введите сторону a: "))
        b = float(input("Введите сторону b: "))
        c = float(input("Введите сторону c: "))
        return a, b, c