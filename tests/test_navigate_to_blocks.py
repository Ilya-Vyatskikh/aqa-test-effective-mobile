import pytest
import allure


@allure.title("Проверка перехода в раздел 'О нас'")
def test_navigate_to_about(main_page, page):
    main_page.open()
    assert main_page.about.is_visible()   # Проверяем, что локатор видим на странице.
                                          # Использую assert, т.к. сайт статичный Tilda, если бы React, Vue - использовал бы expect
    main_page.go_to_about()
    assert '#about' in page.url

@allure.title("Проверка перехода в раздел 'Услуги'")
def test_navigate_to_services(main_page, page):
    main_page.open()
    assert main_page.services.is_visible()
    main_page.go_to_services()
    assert '#moreinfo' in page.url

@allure.title("Проверка перехода в раздел 'Проекты'")
def test_navigate_to_projects(main_page, page):
    main_page.open()
    assert main_page.projects.is_visible()
    main_page.go_to_projects()
    assert '#cases' in page.url

@allure.title("Проверка перехода в раздел 'Отзывы'")
def test_navigate_to_reviews(main_page, page):
    main_page.open()
    assert main_page.reviews.is_visible()
    main_page.go_to_reviews()
    assert '#Reviews' in page.url

@allure.title("Проверка перехода в раздел 'Контакты'")
def test_navigate_to_contacts(main_page, page):
    main_page.open()
    assert main_page.contacts.is_visible()
    main_page.go_to_contacts()
    assert '#contacts' in page.url




