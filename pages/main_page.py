import allure
from playwright.sync_api import Page


class MainPage:
    URL = "https://effective-mobile.ru" # задаем базовый URL, как константу в классе

    def __init__(self, page: Page):  # указываем что pages должен быть объектом Page из Playwright
        self.page = page              # сохраняем переданный объект страницы в атрибуте экземпляра класса
                                      # для дальнейшего использования
        self.about = page.get_by_role("link", name="[ О нас ]")  # определяем локатор ссылки "О нас"
        self.services = page.get_by_role("link", name="[ Услуги ]") # определяем локатор ссылки "Услуги"
        self.projects = page.get_by_role("link", name="[ Проекты ]") # определяем локатор ссылки "Проекты"
        self.reviews = page.get_by_role("link", name="[ Отзывы ]") # определяем локатор ссылки "Отзывы"
        self.contacts = page.get_by_role("link", name="[ Контакты ]") # определяем локатор ссылки "Контакты"


    @allure.step("Открыть главную страницу")
    def open(self):
        self.page.goto(self.URL)

    @allure.step("Перейти в раздел 'О нас'")
    def go_to_about(self):
        self.about.click()

    @allure.step("Перейти в раздел 'Услуги'")
    def go_to_services(self):
        self.services.click()

    @allure.step("Перейти в раздел 'Проекты'")
    def go_to_projects(self):
        self.projects.click()

    @allure.step("Перейти в раздел 'Отзывы'")
    def go_to_reviews(self):
        self.reviews.click()

    @allure.step("Перейти в раздел 'Контакты'")
    def go_to_contacts(self):
        self.contacts.click()

