"""N05 • Kiểm thử giỏ hàng trên AVD chuyên dùng, không xóa dữ liệu ứng dụng."""
import json
import os
import time
from datetime import datetime
from pathlib import Path
from decimal import Decimal
import pytest
from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

PKG = "com.saucelabs.mydemoapp.android"
OUT = Path(os.getenv("EVIDENCE_DIR", "ketqua"))
CASES = [("Black", 1, 1), ("Blue", 2, -1), ("Gray", 3, 1), ("Green", 4, -1),
         ("Blue", 1, 2), ("Green", 2, 2), ("Black", 3, -2), ("Gray", 4, -2)]


class Cart:
    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(
            driver, 10, poll_frequency=0.25,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException))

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
        if not self.d.save_screenshot(str(OUT / (code + ".png"))):
            raise OSError(f"Không lưu được ảnh {code}")
        limit = 5 if 9 <= index <= 16 else 10
        row = dict(limit_seconds=limit, within_limit=elapsed <= limit,
                   code=code, time=datetime.now().isoformat(timespec="seconds"),
                   seconds=elapsed, actual=actual, functional_ok=ok, passed=ok and elapsed <= limit)
        (OUT / (code + ".json")).write_text(json.dumps(row, ensure_ascii=False), encoding="utf8")
        return row

    def snapshot(self, index, start, n):
        self.at("removeBt")
        self.wait.until(lambda d: self.at("noTV").text == str(n))
        name, qty, badge, items, unit, price = [
            self.at(k).text for k in ("titleTV", "noTV", "cartTV", "itemsTV", "priceTV", "totalPriceTV")]
        total = Decimal(price.replace("$", "").strip())
        ok = (name == "Sauce Labs Backpack" and qty == badge == items.split()[0] == str(n)
              and unit.replace(" ", "") == "$29.99" and total == Decimal("29.99") * n)
        return self.record(index, start, f"{name} × {qty}, huy hiệu {badge}, {items}, {price}", ok)

    def prepare(self):
        if not self.d.find_elements(By.ID, PKG + ":id/productRV"):
            self.d.terminate_app(PKG)
            self.d.activate_app(PKG)
        self.at("productRV")
        if self.d.find_elements(By.ID, PKG + ":id/cartTV"):
            pytest.fail("Giỏ phải trống trước khi chạy")
        if self.at("titleTV").text != "Sauce Labs Backpack":
            pytest.fail("Cần danh mục A–Z với Backpack ở đầu")

    def scroll(self, percent=0.8):
        rect = self.d.get_window_rect()
        self.d.execute_script("mobile: swipeGesture", {
            "left": int(rect["width"] * 0.12),
            "top": int(rect["height"] * 0.22),
            "width": int(rect["width"] * 0.76),
            "height": int(rect["height"] * 0.62),
            "direction": "up",
            "percent": percent,
        })

    def scroll_to(self, by, value, percent=0.85, attempts=3):
        for _ in range(attempts):
            els = self.d.find_elements(by, value)
            if els and els[0].is_displayed():
                return els[0]
            self.scroll(percent)
        return self.wait.until(lambda d: d.find_element(by, value))

    def open_backpack(self):
        self.tap("productIV")
        try:
            WebDriverWait(
                self.d, 5, poll_frequency=0.25,
                ignored_exceptions=(NoSuchElementException, StaleElementReferenceException),
            ).until(lambda d: d.find_element(By.ID, PKG + ":id/rattingLL"))
        except Exception:
            if self.d.find_elements(By.ID, PKG + ":id/productRV"):
                self.tap("productIV")
            self.at("rattingLL")

    def form(self, fields):
        for key, value in fields.items():
            self.at(key).send_keys(value)
            if self.d.is_keyboard_shown():
                self.d.hide_keyboard()
        self.scroll_to(By.ID, PKG + ":id/paymentBtn").click()


@pytest.mark.parametrize("case", range(1, 9))
def test_cart(driver, case):
    # Arrange
    c = Cart(driver)
    color, n, change = CASES[case - 1]
    c.prepare()

    # Act
    # Ghi lại từng trạng thái trước khi thao tác tiếp theo thay đổi giỏ.
    start = time.monotonic()
    c.open_backpack()
    c.scroll(0.75)
    c.scroll_to(By.ACCESSIBILITY_ID, color + " color").click()
    if n > 1:
        c.scroll_to(By.ID, PKG + ":id/plusIV")
    c.quantity(n - 1)
    c.scroll_to(By.ID, PKG + ":id/cartBt").click()
    c.at("cartTV")
    c.tap("cartRL")
    added = c.snapshot(case, start, n)

    start = time.monotonic()
    c.quantity(change)
    updated = c.snapshot(case + 8, start, n + change)

    start = time.monotonic()
    c.tap("removeBt")
    title = c.at("noItemTitleTV").text
    button = c.at("shoppingBt").text
    empty = not driver.find_elements(By.ID, PKG + ":id/cartTV")
    removed = c.record(case + 16, start, f"{title}, {button}, ẩn huy hiệu = {empty}",
                       empty and title == "No Items" and button == "Go Shopping")
    c.tap("shoppingBt")
    catalog = c.at("productTV").text

    # Assert
    for result in (added, updated, removed):
        assert result["functional_ok"], f"{result['code']} • {result['actual']}"
        assert result["within_limit"], (
            f"{result['code']} vượt ngưỡng nội bộ của nhóm: "
            f"{result['seconds']} s > {result['limit_seconds']} s"
        )
    assert catalog == "Products"


def test_checkout(driver):
    """Luồng demo dùng dữ liệu thử của ứng dụng Sauce Labs."""
    # Arrange
    c = Cart(driver)
    c.prepare()
    address = dict(fullNameET="Nhom Nam", address1ET="12 Demo", cityET="Hanoi",
                   zipET="10000", countryET="Vietnam")
    card = dict(nameET="Nhom Nam", cardNumberET="4111111111111111",
                expirationDateET="1230", securityCodeET="123")

    # Act
    c.tap("menuIV")
    c.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Log In"]')).click()
    c.tap("username1TV")
    c.tap("loginBtn")
    c.at("productRV")
    product = c.at("titleTV").text
    c.open_backpack()
    c.scroll_to(By.ID, PKG + ":id/cartBt").click()
    c.at("cartTV")
    c.tap("cartRL")
    cart_product = c.at("titleTV").text
    quantity = c.at("noTV").text
    subtotal = c.at("totalPriceTV").text.replace(" ", "")
    c.tap("cartBt")
    c.form(address)
    c.form(card)
    total = c.at("totalAmountTV").text.replace(" ", "")
    review_saved = driver.save_screenshot(str(OUT / "review.png"))
    c.tap("paymentBtn")
    confirmation = c.at("completeTV").text
    complete_saved = driver.save_screenshot(str(OUT / "complete.png"))

    # Assert
    assert product == cart_product == "Sauce Labs Backpack"
    assert quantity == "1"
    assert subtotal == "$29.99"
    assert total == "$35.98"
    assert confirmation == "Checkout Complete"
    assert review_saved and complete_saved
