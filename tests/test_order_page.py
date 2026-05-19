import allure
import pytest
import data
from locators.order_page_locators import OrderPageLocators


@allure.title("Оформление заказа")
class TestOrderPage:
    @pytest.mark.parametrize(
        ("order_data", "scroll", "order_button"),  # Кортеж с именами параметров
        [
            (
                data.ORDER_DATA_1,
                OrderPageLocators.ORDER_BUTTON_TOP,
                OrderPageLocators.ORDER_BUTTON_TOP,
            ),
            (
                data.ORDER_DATA_2,
                OrderPageLocators.STATUS_TEXT,
                OrderPageLocators.ORDER_BUTTON_HOME,
            ),
        ],
    )
    def test_make_order(self, order_data, scroll, order_button, order_page):
        order_page.go_to_order(scroll, order_button)
        order_page.fill_first_block_of_order(order_data)
        order_page.click_on_continue_button()
        order_page.fill_second_block_of_order(order_data)
        order_page.click_on_confirm_button()
        order_page.click_on_modal_confirm_button()
        assert "Заказ оформлен" in order_page.get_text_modal_success()
