from django.http import HttpResponse


def index(request):
    html = """
    <!DOCTYPE html>
    <html lang="uk">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Django Deployment Theory - Olga</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: #333;
                line-height: 1.6;
                padding: 20px;
                min-height: 100vh;
            }

            .container {
                max-width: 1200px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                overflow: hidden;
            }

            .header {
                background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
                color: white;
                padding: 40px;
                text-align: center;
            }

            .header h1 {
                font-size: 2.5em;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
            }

            .header p {
                font-size: 1.2em;
                opacity: 0.9;
            }

            .content {
                padding: 40px;
            }

            .section {
                margin-bottom: 40px;
                padding: 30px;
                background: #f8f9fa;
                border-radius: 15px;
                border-left: 5px solid #667eea;
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }

            .section:hover {
                transform: translateY(-5px);
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
            }

            .section h2 {
                color: #667eea;
                margin-bottom: 20px;
                font-size: 1.8em;
                display: flex;
                align-items: center;
                gap: 10px;
            }

            .section h3 {
                color: #2c5364;
                margin: 20px 0 10px 0;
                font-size: 1.3em;
            }

            .section h4 {
                color: #764ba2;
                margin: 15px 0 10px 0;
                font-size: 1.1em;
            }

            .section ul {
                margin-left: 20px;
                margin-top: 10px;
            }

            .section li {
                margin-bottom: 10px;
                padding-left: 10px;
            }

            .code-block {
                background: #1e1e1e;
                color: #d4d4d4;
                padding: 20px;
                border-radius: 10px;
                overflow-x: auto;
                margin: 15px 0;
                font-family: 'Courier New', monospace;
                font-size: 0.9em;
            }

            .highlight {
                background: linear-gradient(120deg, #ffd89b 0%, #19547b 100%);
                background-clip: text;
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                font-weight: bold;
            }

            .badge {
                display: inline-block;
                padding: 5px 15px;
                background: #667eea;
                color: white;
                border-radius: 20px;
                font-size: 0.9em;
                margin-right: 10px;
            }

            .warning {
                background: #fff3cd;
                border-left: 5px solid #ffc107;
                padding: 15px;
                margin: 15px 0;
                border-radius: 5px;
            }

            .success {
                background: #d4edda;
                border-left: 5px solid #28a745;
                padding: 15px;
                margin: 15px 0;
                border-radius: 5px;
            }

            .footer {
                background: #2c5364;
                color: white;
                text-align: center;
                padding: 30px;
                margin-top: 40px;
            }

            .emoji {
                font-size: 1.5em;
                margin-right: 10px;
            }

            @media (max-width: 768px) {
                .header h1 {
                    font-size: 1.8em;
                }

                .content {
                    padding: 20px;
                }

                .section {
                    padding: 20px;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🚀 Django Deployment на PythonAnywhere</h1>
                <p>Теоретичні питання та відповіді</p>
                <p style="opacity: 0.7; margin-top: 10px;">by Olga</p>
            </div>

            <div class="content">
                <!-- Секція 1 -->
                <div class="section">
                    <h2><span class="emoji">🔒</span> 1. Налаштування Продакшну (DEBUG = True)</h2>

                    <h3>Чому небезпечно залишати DEBUG = True на продакшні?</h3>

                    <h4>Основні загрози:</h4>

                    <div class="warning">
                        <strong>⚠️ Загроза #1: Витік чутливої інформації</strong>
                        <p>При DEBUG = True Django показує детальні сторінки помилок з повним стеком викликів, 
                        змінними середовища, налаштуваннями бази даних, шляхами до файлів. 
                        Зловмисники можуть використати цю інформацію для атак.</p>
                    </div>

                    <div class="warning">
                        <strong>⚠️ Загроза #2: Розкриття структури проєкту</strong>
                        <p>Детальні помилки показують внутрішню архітектуру застосунку, імена моделей, 
                        використовувані бібліотеки та їх версії, що полегшує пошук вразливостей.</p>
                    </div>

                    <h4>Додаткові ризики:</h4>
                    <ul>
                        <li>💣 Витік SECRET_KEY та інших конфіденційних даних</li>
                        <li>📈 Збільшене навантаження на пам'ять (Django зберігає всі SQL-запити)</li>
                        <li>😟 Погана користувацька experience (технічні помилки замість дружніх повідомлень)</li>
                    </ul>

                    <div class="code-block">
# ❌ НЕБЕЗПЕЧНО на продакшні
DEBUG = True

# ✅ ПРАВИЛЬНО на продакшні
DEBUG = False
                    </div>
                </div>

                <!-- Секція 2 -->
                <div class="section">
                    <h2><span class="emoji">🌐</span> 2. ALLOWED_HOSTS</h2>

                    <h3>Призначення:</h3>
                    <p><span class="highlight">ALLOWED_HOSTS</span> - це список доменних імен/IP-адрес, 
                    які можуть обслуговувати ваш Django-застосунок. Це захист від атак типу HTTP Host header.</p>

                    <h3>Що відбудеться без правильного налаштування?</h3>

                    <div class="warning">
                        <strong>⛔ Помилка 400 Bad Request</strong>
                        <p>Якщо DEBUG = False і домен PythonAnywhere не додано до ALLOWED_HOSTS, 
                        Django поверне помилку <strong>400 Bad Request</strong> для всіх запитів. 
                        Застосунок просто не буде працювати!</p>
                    </div>

                    <h4>Приклад правильного налаштування:</h4>
                    <div class="code-block">
# settings.py
ALLOWED_HOSTS = [
    'yourusername.pythonanywhere.com',
    'www.yourdomain.com',
    'localhost',  # для локальної розробки
]
                    </div>

                    <div class="success">
                        ✅ <strong>Порада:</strong> Завжди додавайте ваш продакшн домен до ALLOWED_HOSTS перед розгортанням!
                    </div>
                </div>

                <!-- Секція 3 -->
                <div class="section">
                    <h2><span class="emoji">⚙️</span> 3. WSGI vs runserver</h2>

                    <h3>Що таке WSGI?</h3>
                    <p><span class="highlight">WSGI (Web Server Gateway Interface)</span> - 
                    це стандартний інтерфейс між веб-серверами та Python веб-застосунками. 
                    У продакшн-середовищі WSGI-сервер обробляє HTTP-запити та передає їх Django.</p>

                    <h3>Принципові відмінності:</h3>

                    <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                        <thead>
                            <tr style="background: #667eea; color: white;">
                                <th style="padding: 15px; text-align: left;">Критерій</th>
                                <th style="padding: 15px; text-align: left;">runserver 🐌</th>
                                <th style="padding: 15px; text-align: left;">WSGI 🚀</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr style="background: #f8f9fa;">
                                <td style="padding: 15px;"><strong>Продуктивність</strong></td>
                                <td style="padding: 15px;">Однопотоковий, повільний</td>
                                <td style="padding: 15px;">Багатопотоковий, швидкий</td>
                            </tr>
                            <tr>
                                <td style="padding: 15px;"><strong>Безпека</strong></td>
                                <td style="padding: 15px;">Вразливості безпеки</td>
                                <td style="padding: 15px;">Безпечний для продакшну</td>
                            </tr>
                            <tr style="background: #f8f9fa;">
                                <td style="padding: 15px;"><strong>Стабільність</strong></td>
                                <td style="padding: 15px;">Може падати, перезавантажується</td>
                                <td style="padding: 15px;">Стабільний, має recovery</td>
                            </tr>
                            <tr>
                                <td style="padding: 15px;"><strong>Інтеграція</strong></td>
                                <td style="padding: 15px;">Автономний сервер</td>
                                <td style="padding: 15px;">Працює з Nginx, Apache</td>
                            </tr>
                            <tr style="background: #f8f9fa;">
                                <td style="padding: 15px;"><strong>Призначення</strong></td>
                                <td style="padding: 15px;">Тільки для розробки</td>
                                <td style="padding: 15px;">Для продакшн-серверів</td>
                            </tr>
                        </tbody>
                    </table>

                    <div class="warning">
                        ⚠️ <strong>ВАЖЛИВО:</strong> Ніколи не використовуйте <code>python manage.py runserver</code> 
                        на продакшн-сервері!
                    </div>
                </div>

                <!-- Секція 4 -->
                <div class="section">
                    <h2><span class="emoji">📦</span> 4. Статичні Файли (collectstatic)</h2>

                    <h3>Що робить команда collectstatic?</h3>
                    <p>Команда <code>python manage.py collectstatic</code> збирає всі статичні файли 
                    (CSS, JavaScript, зображення) з різних місць вашого проєкту та всіх застосунків 
                    в <strong>одну директорію</strong>.</p>

                    <h3>Чому це потрібно?</h3>
                    <div class="success">
                        <p>У продакшні Django <strong>НЕ обслуговує</strong> статичні файли автоматично 
                        (на відміну від режиму розробки). Веб-сервер (Nginx, Apache) або CDN повинні 
                        віддавати статичні файли безпосередньо - це <strong>набагато ефективніше</strong>!</p>
                    </div>

                    <h3>Куди збираються файли?</h3>
                    <p>Файли збираються в директорію, визначену змінною <span class="badge">STATIC_ROOT</span>:</p>

                    <div class="code-block">
# settings.py
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# URL-префікс для статичних файлів
STATIC_URL = '/static/'

# Директорія для збору статичних файлів
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
# або
STATIC_ROOT = '/home/username/myproject/staticfiles'
                    </div>

                    <h4>Процес роботи:</h4>
                    <ol style="margin-left: 20px; margin-top: 15px;">
                        <li style="margin-bottom: 10px;">
                            <strong>Розробка:</strong> Django автоматично знаходить статичні файли
                        </li>
                        <li style="margin-bottom: 10px;">
                            <strong>Перед деплоєм:</strong> Виконуємо <code>collectstatic</code>
                        </li>
                        <li style="margin-bottom: 10px;">
                            <strong>На продакшні:</strong> Веб-сервер віддає файли з STATIC_ROOT
                        </li>
                    </ol>

                    <div class="code-block">
# Виконання команди
$ python manage.py collectstatic --noinput

# Результат
Copying '/path/to/static/css/style.css'
Copying '/path/to/static/js/script.js'
...
150 static files copied to '/home/user/staticfiles'
                    </div>
                </div>
            </div>

            <div class="footer">
                <h3>🎓 Завдання виконано!</h3>
                <p>Django розгорнуто на PythonAnywhere</p>
                <p style="margin-top: 10px; opacity: 0.8;">
                    Made with ❤️ by Olga | 
                    Powered by Django 🐍 & PythonAnywhere ☁️
                </p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)