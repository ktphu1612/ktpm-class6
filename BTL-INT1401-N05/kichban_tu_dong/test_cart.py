"""N05 • Kiểm thử giỏ hàng trên AVD chuyên dùng, không xóa dữ liệu ứng dụng."""
import json
import os
import time
from datetime import datetime
from pathlib import Path
from decimal import Decimal
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait

PKG = "com.saucelabs.mydemoapp.android"
OUT = Path(os.getenv("EVIDENCE_DIR", "ketqua"))
CASES = [("Black", 1, 1), ("Blue", 2, -1), ("Gray", 3, 1), ("Green", 4, -1),
         ("Blue", 1, 2), ("Green", 2, 2), ("Black", 3, -2), ("Gray", 4, -2)]


@pytest.fixture(scope="session")
def driver():
    OUT.mkdir(parents=True, exist_ok=True)
    options = UiAutomator2Options().load_capabilities({
        "platformName": "Android", "appium:automationName": "UiAutomator2",
        "appium:udid": os.environ["ANDROID_SERIAL"], "appium:appPackage": PKG,
        "appium:appActivity": ".view.activities.SplashActivity", "appium:appWaitActivity": ".view.activities.MainActivity",
        "appium:noReset": True, "appium:forceAppLaunch": True,
        "appium:autoGrantPermissions": False})
    d = webdriver.Remote(os.getenv("APPIUM_URL", "http://127.0.0.1:4731"), options=options)
    try:
        yield d
    finally:
        d.quit()


class Cart:
    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(driver, 10, poll_frequency=0.25)

    def at(self, key):
        return self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/" + key))

    def tap(self, key):
        self.at(key).click()

    def quantity(self, delta):
        for _ in range(abs(delta)):
            self.tap("plusIV" if delta > 0 else "minusIV")

    def record(self, index, start, actual, ok):
        code = f"TC-{index:02}"
        elapsed = round(time.monotonic() - start, 3)
        assert self.d.save_screenshot(str(OUT / (code + ".png")))
        row = dict(code=code, time=datetime.now().isoformat(timespec="seconds"),
                   seconds=elapsed, actual=actual, passed=ok)
        (OUT / (code + ".json")).write_text(json.dumps(row, ensure_ascii=False), encoding="utf8")
        assert ok, actual

    def verify(self, index, start, n):
        self.wait.until(lambda d: self.at("noTV").text == str(n))
        name, qty, badge, items, unit, price = [
            self.at(k).text for k in ("titleTV", "noTV", "cartTV", "itemsTV", "priceTV", "totalPriceTV")]
        total = Decimal(price.replace("$", "").strip())
        ok = (name == "Sauce Labs Backpack" and qty == badge == items.split()[0] == str(n)
              and unit.replace(" ", "") == "$29.99" and total == Decimal("29.99") * n)
        self.record(index, start, f"{name} × {qty}, huy hiệu {badge}, {items}, {price}", ok)


@pytest.mark.parametrize("case", range(1, 9))
def test_cart(driver, case):
    # Arrange: chỉ chạy trên máy thử riêng, bắt đầu từ Products, giỏ trống.
    c = Cart(driver)
    color, n, change = CASES[case - 1]
    c.at("productRV")
    assert not driver.find_elements(By.ID, PKG + ":id/cartTV"), "Giỏ phải trống trước khi chạy"
    assert c.at("titleTV").text == "Sauce Labs Backpack"
    start = time.monotonic()
    # Act / Assert: thêm sản phẩm và đối chiếu ba vị trí hiển thị số lượng.
    c.tap("productIV")
    driver.execute_script("mobile: swipeGesture", {
        "left": 80, "top": 300, "width": 550, "height": 900, "direction": "up", "percent": 0.85})
    c.wait.until(lambda d: d.find_element(By.ACCESSIBILITY_ID, color + " color")).click()
    c.quantity(n - 1)
    c.tap("cartBt")
    c.at("cartTV")
    c.tap("cartRL")
    c.verify(case, start, n)

    # Act / Assert: đổi số lượng, tính tiền bằng số thập phân.
    start = time.monotonic()
    c.quantity(change)
    c.verify(case + 8, start, n + change)

    # Act / Assert: xóa cả dòng và quay lại danh mục.
    start = time.monotonic()
    c.tap("removeBt")
    title = c.at("noItemTitleTV").text
    button = c.at("shoppingBt").text
    empty = not driver.find_elements(By.ID, PKG + ":id/cartTV")
    c.record(case + 16, start, f"{title}, {button}, ẩn huy hiệu = {empty}",
             empty and title == "No Items" and button == "Go Shopping")
    c.tap("shoppingBt")
    assert c.at("productTV").text == "Products"


def test_checkout(driver):
    """Luồng demo dùng dữ liệu thử của ứng dụng Sauce Labs."""
    c = Cart(driver)

    def scroll():
        driver.execute_script("mobile: swipeGesture", {
            "left": 80, "top": 300, "width": 550, "height": 900, "direction": "up", "percent": 0.8})

    def form(fields):
        for key, value in fields.items():
            c.at(key).send_keys(value)
            if driver.is_keyboard_shown():
                driver.hide_keyboard()
        scroll()
        c.tap("paymentBtn")

    c.at("productRV")
    assert not driver.find_elements(By.ID, PKG + ":id/cartTV")
    c.tap("menuIV")
    c.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Log In"]')).click()
    c.tap("username1TV")
    c.tap("loginBtn")
    c.at("productRV")
    assert c.at("titleTV").text == "Sauce Labs Backpack"
    c.tap("productIV")
    scroll()
    c.tap("cartBt")
    c.at("cartTV")
    c.tap("cartRL")
    assert c.at("titleTV").text == "Sauce Labs Backpack"
    assert c.at("noTV").text == "1"
    assert c.at("totalPriceTV").text.replace(" ", "") == "$29.99"
    c.tap("cartBt")
    form(dict(fullNameET="Nhom Nam", address1ET="12 Demo", cityET="Hanoi",
              zipET="10000", countryET="Vietnam"))
    form(dict(nameET="Nhom Nam", cardNumberET="4111111111111111",
              expirationDateET="1230", securityCodeET="123"))
    assert c.at("totalAmountTV").text.replace(" ", "") == "$35.98"
    driver.save_screenshot(str(OUT / "review.png"))
    c.tap("paymentBtn")
    assert c.at("completeTV").text == "Checkout Complete"
    driver.save_screenshot(str(OUT / "complete.png"))
