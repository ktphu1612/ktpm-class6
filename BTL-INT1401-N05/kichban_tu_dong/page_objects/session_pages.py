from appium.webdriver.common.appiumby import AppiumBy

from .base_page import BasePage


class MenuPage(BasePage):
    MENU_BUTTON = "menuIV"
    MENU_CONTAINER = "menuRV"
    MENU_ITEMS = "itemTV"

    def open(self):
        if not self.is_visible(self.MENU_CONTAINER):
            self.click_id(self.MENU_BUTTON)
        self.wait.until(
            lambda _: self.driver.find_elements(
                AppiumBy.ID, self.by_id(self.MENU_ITEMS)
            )
        )

    def items(self):
        return [
            item.text
            for item in self.driver.find_elements(
                AppiumBy.ID, self.by_id(self.MENU_ITEMS)
            )
        ]

    def select(self, label):
        self.open()
        self.driver.find_element(
            AppiumBy.XPATH,
            f'//*[@resource-id="{self.by_id(self.MENU_ITEMS)}" and @text="{label}"]',
        ).click()


class LoginPage(BasePage):
    LOGIN_BUTTON = "loginBtn"
    USERNAME_FIELD = "nameET"
    PASSWORD_FIELD = "passwordET"

    def wait_until_loaded(self):
        return self.wait_for_id(self.LOGIN_BUTTON)

    def login_with_first_sample_user(self):
        self.click_id("username1TV")
        self.click_id(self.LOGIN_BUTTON)
