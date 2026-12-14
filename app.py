from flask import Flask, request, render_template_string
from converter import Converter

app = Flask(__name__)

# Это HTML-код страницы, встроенный прямо в Python (самый дефолтный вид)
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Калькулятор Converter</title>
    <style>
        body { font-family: Arial; margin: 50px; }
        input { padding: 5px; font-size: 16px; }
        button { padding: 5px 10px; font-size: 16px; }
        .result { margin-top: 20px; font-size: 20px; font-weight: bold; color: green; }
        .error { margin-top: 20px; font-size: 20px; font-weight: bold; color: red; }
    </style>
</head>
<body>
    <h2>Срез знаний: Лабораторная работа №4</h2>
    <form method="POST">
        <label>Введите число (x):</label><br><br>
        <input type="number" step="0.1" name="x" required>
        <button type="submit">Вычислить</button>
    </form>

    {% if result is not none %}
        <div class="result">Результат: {{ result }}</div>
    {% endif %}

    {% if error is not none %}
        <div class="error">Ошибка: {{ error }}</div>
    {% endif %}
</body>
</html>
"""


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        try:
            # Получаем число с сайта
            x = float(request.form['x'])
            # Вызываем наш класс Converter
            result = Converter.do(x)
        except ValueError as e:
            # Если ввели 0.0, ловим ошибку
            error = str(e)
        except Exception:
            error = "Некорректный ввод"

    return render_template_string(HTML_PAGE, result=result, error=error)


if __name__ == '__main__':
    app.run(debug=True)