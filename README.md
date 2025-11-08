# Тестовое задание: AQA Python Junior

UI-тесты для главной страницы [effective-mobile.ru](https://effective-mobile.ru) с проверкой переходов по навигационным блокам.

## 🧪 Что проверяется
- Кликабельность и видимость ссылок: `[ О нас ]`, `[ Услуги ]`, `[ Проекты ]`, `[ Отзывы ]`, `[ Контакты ]`
- Корректность URL после перехода (якорные ссылки: `#about`, `#moreinfo`, `#cases`, `#Reviews`, `#contacts`)

## 📦 Стек
- Python 3.10
- Playwright
- pytest
- Allure

## 🚀 Запуск через Docker (рекомендуется)

1. Собрать образ:
   ```bash
   docker build -t aqa-test .
2. Запустить тесты:
   Linux/GitBash
   ```bash
   docker run --rm -v $(pwd)/reports:/app/reports aqa-test
   ```
   Windows PowerShell
   ```powershell
   docker run --rm -v ${PWD}/reports:/app/reports aqa-test
   
3. Посмотреть Allure-отчет:
   ```bash
   allure serve reports/
Примечание: Для просмотра отчёта Allure требуется установка Allure CLI на вашем компьютере.

## 📁 Структура проекта
```
├── pages/                     # Page Object классы
│   └── main_page.py
├── tests/                     # UI-тесты
│   ├── __init__.py
│   ├── conftest.py            # Фикстуры pytest
│   └── test_navigate_to_blocks.py
├── requirements.txt           # Зависимости
├── Dockerfile                 # Сборка Docker-образа
├── README.md                  # Этот файл
└── .gitignore
```
