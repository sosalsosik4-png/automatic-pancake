NeoLMS v3

Запуск в PowerShell:

python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Что есть:
- тёмная и светлая тема
- русский / узбекский / английский интерфейс
- красивые анимации и glassmorphism UI
- dashboard
- курсы
- оценки
- расписание
- посещаемость
- задания + отправка файлов
- уведомления
- сообщения
- teacher panel
- admin panel

Важно:
- тему и язык переключает фронтенд через localStorage
- наполнение данных делается через Django admin
- для полноценной роли teacher можно в админке изменить role у пользователя на teacher
