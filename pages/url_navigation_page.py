import allure
import data
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators


class URLNavigationPage(BasePage):
    @allure.step("Нажатие на Яндекс в хедере")
    def go_to_yandex(self):
        self.click_on_element(BasePageLocators.YANDEX_LINK)
        return self.switch_to_another_tab(self.driver)

    @allure.step("Нажатие на Самокат в хедере")
    def go_to_main_page(self):
        return self.click_on_element(BasePageLocators.SAMOKAT_LINK)
