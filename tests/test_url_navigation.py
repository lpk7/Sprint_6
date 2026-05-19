import allure
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators


class TestURLNavigation:
    @allure.title("Переход на страницу Яндекса из хедера")
    def test_go_to_yandex(self, url_navigetion_page):
        url_navigetion_page.go_to_yandex()
        assert url_navigetion_page.find_element_with_wait(
            BasePageLocators.SEARCH_FIELD_YANDEX
        )

    @allure.title("Переход на главную страницу нажатием на Самокат в хедере")
    def test_go_to_main_page(self, url_navigetion_page):
        url_navigetion_page.go_to_main_page()
        assert "на пару дней" in url_navigetion_page.get_text_from_element(
            MainPageLocators.HOME_HEADER
        )
