import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step("Переход на страницу заказа")
    def go_to_order(self, scroll, order_button):
        self.click_on_button(scroll, order_button)

    @allure.step("Заполнение полей первого блока заказа")
    def fill_first_block_of_order(self, order_data):
        self.find_element_with_wait(OrderPageLocators.NAME_FIELD)
        self.add_text_to_element(OrderPageLocators.NAME_FIELD, order_data["name"])
        self.add_text_to_element(OrderPageLocators.SURNAME_FIELD, order_data["surname"])
        self.add_text_to_element(OrderPageLocators.ADDRESS_FIELD, order_data["address"])
        self.click_on_element(OrderPageLocators.METRO_FIELD)
        self.click_on_element(OrderPageLocators.METRO_OPTION_FIELD)
        self.add_text_to_element(OrderPageLocators.PHONE_FIELD, order_data["phone"])

    @allure.step("Нажатие на кнопку Далее")
    def click_on_continue_button(self):
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнение полей второго блока заказа")
    def fill_second_block_of_order(self, order_data):
        self.find_element_with_wait(OrderPageLocators.DATE_FIELD)
        self.add_text_to_element(OrderPageLocators.DATE_FIELD, order_data["order_date"])
        self.click_on_element(OrderPageLocators.DATE_PICKER)
        self.click_on_element(OrderPageLocators.RENT_DURATION_DROPDOWN)
        self.click_on_element(OrderPageLocators.RENT_DURATION_DROPDOWN_OPTION)
        self.click_on_element(OrderPageLocators.COLOUR_CHECKBOX)
        self.add_text_to_element(OrderPageLocators.COMMENT_FIELD, order_data["comment"])

    @allure.step("Нажатие на кнопку Заказать")
    def click_on_confirm_button(self):
        self.click_on_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Подтверждение заказа в модальном окне")
    def click_on_modal_confirm_button(self):
        self.click_on_element(OrderPageLocators.MODAL_CONFIRM_ORDER_BUTTON)

    def get_text_modal_success(self):
        return self.get_text_from_element(OrderPageLocators.MODAL_SUCCESS_ORDER)
