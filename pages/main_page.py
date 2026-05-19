import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    @allure.step("Нажатие на вопрос")
    def click_on_question(self, num):
        locator_question = self.format_locator(MainPageLocators.QUESTIONS_LOCATOR, num)
        self.scroll_to_element(MainPageLocators.QUESTIONS_LOCATOR_TO_SCROLL)
        self.click_on_element(locator_question)

    @allure.step("Получиние текст ответа")
    def get_answer_text(self, num):
        locator_answer = self.format_locator(MainPageLocators.ANSWER_LOCATOR, num)
        return self.get_text_from_element(locator_answer)

    def check_question_with_answer(self, num):
        self.click_on_question(num)
        return self.get_answer_text(num)
