from selenium.webdriver.common.by import By


class MainPageLocators:
    QUESTIONS_LOCATOR = (By.XPATH, "//*[@id='accordion__heading-{}']")
    QUESTIONS_LOCATOR_TO_SCROLL = (By.XPATH, "//*[@id='accordion__heading-7']")
    ANSWER_LOCATOR = (By.XPATH, "//p/parent::div[@id='accordion__panel-{}']")
    HOME_HEADER = (
        By.XPATH,
        "//div[contains(@class, 'Home_FirstPart__')]/*[contains(@class, 'Home_Header__')]",
    )
