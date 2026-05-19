from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_FIELD = By.XPATH, "//input[@placeholder='* Имя']"
    SURNAME_FIELD = By.XPATH, "//input[@placeholder='* Фамилия']"
    ADDRESS_FIELD = By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"
    METRO_FIELD = By.XPATH, "//input[@placeholder='* Станция метро']"
    METRO_OPTION_FIELD = (
        By.XPATH,
        "//*[contains(text(),'Черкизовская')]",
    )

    PHONE_FIELD = By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"
    NEXT_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'Order_NextButton__')]/button",
    )
    DATE_FIELD = By.XPATH, "//input[@placeholder='* Когда привезти самокат']"
    DATE_PICKER = By.XPATH, "//*[@aria-label='Choose среда, 20-е мая 2026 г.']"
    RENT_DURATION_DROPDOWN = (
        By.XPATH,
        "//div[contains(@class,'Dropdown-root')]",
    )
    RENT_DURATION_DROPDOWN_OPTION = (By.XPATH, "//div[text() = 'четверо суток']")

    COLOUR_CHECKBOX = By.ID, "black"
    COMMENT_FIELD = By.XPATH, "//input[@placeholder='Комментарий для курьера']"
    CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons__')]/button[text()='Заказать']",
    )
    MODAL_CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal__')]//button[text()='Да']",
    )
    MODAL_SUCCESS_ORDER = (By.XPATH, "//*[contains(@class,'Order_ModalHeader__')]")

    ORDER_BUTTON_TOP = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav__')]/button[text()='Заказать']",
    )
    ORDER_BUTTON_HOME = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton__')]/button[text()='Заказать']",
    )

    STATUS_TEXT = By.XPATH, "//*[text()='Курьер забирает самокат']"
