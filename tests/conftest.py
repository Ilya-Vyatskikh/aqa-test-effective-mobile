import pytest
from pages.main_page import MainPage


@pytest.fixture
def main_page(page):            # фикстура создает экземпляр класса MainPage
    return MainPage(page)

@pytest.fixture(scope="session")        # фикстура для настройки контекста
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
        "locale": "ru-RU",
        "timezone_id": "Europe/Moscow",
    }