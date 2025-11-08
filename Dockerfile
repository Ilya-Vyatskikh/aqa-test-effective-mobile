# Используем официальный образ Playwright с Python
FROM mcr.microsoft.com/playwright/python:v1.55.0-jammy

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем Python-зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# Запуск тестов по умолчанию
CMD ["python", "-m", "pytest", "tests/", "--alluredir=./reports"]