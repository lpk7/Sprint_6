import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.url_navigation_page import URLNavigationPage
import links
from selenium import webdriver
from locators.base_page_locators import BasePageLocators


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.go_to_url(links.MAIN_PAGE_URL)
    page.click_on_element(BasePageLocators.RCC_BUTTON)
    return page


@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    page.go_to_url(links.MAIN_PAGE_URL)
    page.click_on_element(BasePageLocators.RCC_BUTTON)
    return page


@pytest.fixture
def url_navigetion_page(driver):
    page = URLNavigationPage(driver)
    page.go_to_url(links.ORDER_PAGE_URL)
    page.click_on_element(BasePageLocators.RCC_BUTTON)
    return page
