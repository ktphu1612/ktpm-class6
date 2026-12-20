from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
)
from selenium.webdriver.support.ui import WebDriverWait


APP_PACKAGE = "com.saucelabs.mydemoapp.android"


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            timeout,
            poll_frequency=0.25,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException,
            ),
        )

    def by_id(self, resource_id):
        return f"{APP_PACKAGE}:id/{resource_id}"

    def find_id(self, resource_id):
        return self.driver.find_element(AppiumBy.ID, self.by_id(resource_id))

    def wait_for_id(self, resource_id):
        return self.wait.until(lambda _: self.find_id(resource_id))

    def click_id(self, resource_id):
        self.wait_for_id(resource_id).click()

    def text_of(self, resource_id):
        return self.wait_for_id(resource_id).text.strip()

    def is_visible(self, resource_id):
        elements = self.driver.find_elements(AppiumBy.ID, self.by_id(resource_id))
        return bool(elements and elements[0].is_displayed())

    def swipe(self, direction="up", percent=0.8):
        rect = self.driver.get_window_rect()
        self.driver.execute_script(
            "mobile: swipeGesture",
            {
                "left": int(rect["width"] * 0.1),
                "top": int(rect["height"] * 0.22),
                "width": int(rect["width"] * 0.8),
                "height": int(rect["height"] * 0.62),
                "direction": direction,
                "percent": percent,
            },
        )
