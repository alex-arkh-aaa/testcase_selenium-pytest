### 1. Установка

# Создать виртуальное окружение
python -m venv venv

# Активировать (Windows)
.\venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt


# Основная команда
pytest test.py --browser=firefox -v

# С генерацией отчета Allure
pytest test.py --browser=firefox -v --alluredir=allure-results
allure generate allure-results -o allure-report --clean
allure open allure-report


# Доступные опции
--browser=firefox       # Выбор браузера
--headless              # Режим без GUI
--browser-version=latest # Версия браузера
-v                      # Подробный вывод