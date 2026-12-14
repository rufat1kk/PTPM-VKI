from abc import ABC, abstractmethod


class Notifier(ABC):
    """Интерфейс сторонней зависимости (отправка результата)."""

    @abstractmethod
    def send(self, message: str) -> bool:
        ...


class EmailNotifier(Notifier):
    """Имитация отправки на email-сервер."""

    def send(self, message: str) -> bool:
        print(f"[EMAIL] Отправлено: {message}")
        return True