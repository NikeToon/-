# server.py

from flask import Flask, request, render_template, redirect, url_for
import json
from datetime import datetime

# Создаем экземпляр приложения Flask
app = Flask(__name__)

# Имя файла, куда будут сохраняться данные
DATA_FILE = "registrations.txt"

# --- 1. Обработка GET-запроса: Отдача формы ---
@app.route('/', methods=['GET'])
def show_registration_form():
    """Отправляет клиенту HTML-файл с формой."""
    # Вместо render_template, мы просто читаем и отдаем содержимое index.html
    # В реальном проекте лучше использовать render_template
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "Ошибка: Файл index.html не найден.", 500

# --- 2. Обработка POST-запроса: Прием и сохранение данных ---
@app.route('/register', methods=['POST'])
def register_user():
    """Принимает данные формы и сохраняет их в файл."""
    
    # Получаем данные, отправленные из формы (из тела POST-запроса)
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password') # В реальном проекте пароли НИКОГДА не сохраняют в открытом виде!

    if not all([username, email, password]):
        return "Ошибка: Не все поля заполнены.", 400

    # Создаем объект для записи
    registration_data = {
        "timestamp": datetime.now().isoformat(),
        "username": username,
        "email": email,
        "password": password # Опять же, только для учебного примера
    }

    # Сохраняем данные в файл в формате JSON (каждая запись на новой строке)
    try:
        with open(DATA_FILE, 'a', encoding='utf-8') as f:
            # Записываем данные и добавляем перевод строки
            f.write(json.dumps(registration_data) + '\n')
            
        # Возвращаем успешный ответ (можно перенаправить на страницу "Спасибо")
        return f"""
        <html>
            <head><title>Успех</title></head>
            <body>
                <h2>Регистрация прошла успешно!</h2>
                <p>Данные пользователя {username} сохранены на сервере.</p>
                <p><a href="/">Вернуться к форме</a></p>
            </body>
        </html>
        """
        
    except Exception as e:
        # В случае ошибки записи в файл
        return f"Произошла ошибка при сохранении данных: {e}", 500

# Запуск сервера
if __name__ == '__main__':
    # Сервер запускается на хосте 127.0.0.1 (localhost) и порту 5000
    print("Сервер запущен. Откройте http://127.0.0.1:5000/ в браузере.")
    app.run(debug=True)