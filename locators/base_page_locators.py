from selenium.webdriver.common.by import By


class BasePageLocators:
    RCC_BUTTON = By.ID, "rcc-confirm-button"
    YANDEX_LINK = By.XPATH, "//*[contains(@class,'Header_LogoYandex__')]"
    SAMOKAT_LINK = By.XPATH, "//*[contains(@class,'Header_LogoScooter__')]"

    SEARCH_FIELD_YANDEX = By.XPATH, "//input[@placeholder='Найдётся всё']"
