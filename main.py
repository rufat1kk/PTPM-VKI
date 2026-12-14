from calculator import TriangleCalculator
from database import TriangleDatabase
from user_io import ConsoleUserIO
from notifier import EmailNotifier
from controller import TriangleController


def main():
    controller = TriangleController(
        calculator=TriangleCalculator(),
        database=TriangleDatabase("triangles.db"),
        user_io=ConsoleUserIO(),
        notifier=EmailNotifier(),
    )
    result = controller.process()
    print("Результат:", result)


if __name__ == "__main__":
    main()