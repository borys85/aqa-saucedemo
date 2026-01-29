# AQA Python - Saucedemo Login Tests

## ⚠️ Важно

Тесты требуют доступа к [https://www.saucedemo.com](https://www.saucedemo.com).  
Если сайт недоступен в вашем регионе, используйте средства обхода блокировок (VPN и т.п.).

Браузер: **Microsoft Edge** (Chrome не требуется).

## 📋 Описание

Проект содержит 5 автоматизированных тестов, проверяющих различные сценарии авторизации:
- ✅ Успешный логин стандартного пользователя
- ❌ Логин с неверным паролем
- 🔒 Логин заблокированного пользователя
- 📭 Логин с пустыми полями
- ⏱️ Логин пользователя с возможными задержками (performance_glitch_user)

## 🛠️ Технологии

- **Python 3.10**
- **Selenium WebDriver** - автоматизация браузера
- **pytest** - фреймворк для тестирования
- **Allure** - генерация отчетов
- **Page Object Pattern** - архитектура тестов
- **Docker** - контейнеризация

## 📦 Установка

### Локальная установка

1. **Клонировать репозиторий**
   ```bash
   git clone <repository-url>
   cd aqa-saucedemo

2. Создать и активировать виртуальное окружение
# Windows
python -m venv venv
venv\Scripts\Activate.ps1

3. Установить зависимости
pip install -r requirements.txt

4. Установить Allure CLI (для генерации отчётов
# Через Scoop (Windows)
scoop install allure

▶️ Запуск тестов

Базовый запуск
pytest -v

Запуск с генерацией Allure-отчёта
# Запустить тесты и сохранить результаты
pytest --alluredir=allure-results

# Сгенерировать и открыть отчёт
allure serve allure-results

Запуск без Allure (если не установлен)
pytest -v --disable-warnings

🐳 Docker

Сборка образа
docker build -t aqa-saucedemo .

Запуск тестов в контейнере
docker run --rm aqa-saucedemo

📁 Структура проекта
aqa-saucedemo/
├── pages/
│   ├── base_page.py
│   └── login_page.py
├── tests/
│   └── test_login.py
├── utils/
│   └── wait_utils.py
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── README.md
└── .gitignore

🧪 Пример успешного выполнения
collected 5 items

tests/test_login.py::TestLogin::test_successful_login PASSED
tests/test_login.py::TestLogin::test_login_with_invalid_password PASSED
tests/test_login.py::TestLogin::test_login_locked_out_user PASSED
tests/test_login.py::TestLogin::test_login_with_empty_fields PASSED
tests/test_login.py::TestLogin::test_login_performance_glitch_user PASSED

5 passed in 25.84s

📄 Лицензия
Проект распространяется по лицензии MIT.