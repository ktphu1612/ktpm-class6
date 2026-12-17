"""N05 • Kiểm thử cụm Phiên: Đăng nhập, Đăng xuất, Trạng thái phiên.

Kiều Thiên Phú (A48546) — KBA-10, TC-27 đến TC-35.
Dùng chung fixture `driver` (phạm vi session) từ conftest.py để tránh xung đột phiên Appium.
Mỗi bài tự chuẩn bị và khôi phục trạng thái nên chạy riêng lẻ hay chung bộ đều đúng.
"""
import json
import os
import time
from datetime import datetime
from pathlib import Path

from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait

PKG = "com.saucelabs.mydemoapp.android"
OUT = Path(os.getenv("EVIDENCE_DIR", "ketqua"))
DRAWER_RETRY = 6


class Session:
    """Bọc các thao tác phiên để mỗi ca kiểm thử tự dựng lại trạng thái."""

    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(driver, 20, poll_frequency=0.25)
        OUT.mkdir(parents=True, exist_ok=True)

    # ---------- hạ tầng ----------
    def at(self, key):
        return self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/" + key))

    def dialog(self, key):
        """Hộp thoại AppCompat đặt tiền tố resource-id không ổn định.

        Có lúc là android:id/alertTitle, có lúc là <gói ứng dụng>:id/alertTitle,
        nên phải so khớp phần đuôi thay vì cả chuỗi.
        """
        return self.wait.until(lambda d: d.find_element(
            By.XPATH, f'//*[contains(@resource-id, ":id/{key}")]'))

    def exists(self, key):
        return bool(self.d.find_elements(By.ID, PKG + ":id/" + key))

    def restart(self):
        """Đưa ứng dụng về màn danh mục, giữ nguyên trạng thái phiên đang có."""
        self.d.terminate_app(PKG)
        time.sleep(1.2)
        self.d.activate_app(PKG)
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))
        time.sleep(1.0)

    def open_menu(self):
        """Mở ngăn kéo; bấm lại nếu lần đầu chưa kịp hiện danh sách mục."""
        for _ in range(DRAWER_RETRY):
            if self.menu_items():
                time.sleep(0.6)          # chờ hết hoạt ảnh mở ngăn kéo
                return
            self.at("menuIV").click()
            time.sleep(0.9)
        raise AssertionError("Không mở được ngăn kéo menu")

    def menu_items(self):
        return [e.text for e in self.d.find_elements(By.ID, PKG + ":id/itemTV")]

    def close_menu(self):
        size = self.d.get_window_size()
        self.d.execute_script("mobile: clickGesture", {
            "x": int(size["width"] * 0.95), "y": int(size["height"] * 0.5)})
        time.sleep(0.8)

    def tap_item(self, label):
        """UiAutomator2 đặt tên thuộc tính là resource-id, không phải id."""
        els = self.d.find_elements(
            By.XPATH, f'//*[@resource-id="{PKG}:id/itemTV" and @text="{label}"]')
        if not els:
            raise AssertionError(f"Không có mục menu {label!r}; menu hiện tại: {self.menu_items()}")
        els[0].click()
        time.sleep(1.3)

    # ---------- nghiệp vụ ----------
    def on_login_screen(self):
        return self.exists("loginBtn")

    def login_valid(self):
        """Đăng nhập bằng tài khoản mẫu; nếu đã có phiên thì giữ nguyên."""
        if not self.exists("productRV"):
            self.restart()
        self.open_menu()
        if "Log Out" in self.menu_items():
            self.close_menu()
            return
        self.tap_item("Log In")
        self.at("username1TV").click()
        time.sleep(0.6)
        self.at("loginBtn").click()
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))
        time.sleep(0.8)

    def open_logout_dialog(self):
        """Mở hộp thoại đăng xuất và trả về tiêu đề của nó."""
        self.open_menu()
        self.tap_item("Log Out")
        return self.dialog("alertTitle").text

    def logout_ok(self):
        self.open_logout_dialog()
        self.dialog("button1").click()
        time.sleep(1.8)

    def ensure_logged_out(self):
        if not self.exists("productRV"):
            self.restart()
        self.open_menu()
        if "Log Out" in self.menu_items():
            self.logout_ok()
            self.restart()
            self.open_menu()
        state = self.menu_items()
        self.close_menu()
        return "Log Out" not in state

    def clear_cart(self):
        """Xóa toàn bộ sản phẩm trong giỏ và quay về màn Products."""
        self.restart()
        if not self.exists("cartTV"):
            return True
        self.at("cartRL").click()
        self.wait.until(lambda d: self.exists("removeBt") or self.exists("noItemTitleTV"))
        while self.exists("removeBt"):
            self.at("removeBt").click()
            time.sleep(0.8)
        if self.exists("shoppingBt"):
            self.at("shoppingBt").click()
            self.at("productRV")
        return not self.exists("cartTV")

    def screenshot(self, code):
        path = OUT / (code + ".png")
        if not self.d.save_screenshot(str(path)):
            raise OSError(f"Không lưu được ảnh {path}")
        return str(path)

    def record(self, code, actual, passed):
        row = dict(code=code, time=datetime.now().isoformat(timespec="seconds"),
                   actual=actual, passed=passed, image=(OUT / f"{code}.png").as_posix())
        (OUT / (code + ".json")).write_text(json.dumps(row, ensure_ascii=False), encoding="utf8")
        return row


# ======================= TC-27 — Đăng nhập mẫu hợp lệ =======================
def test_login_valid(driver):
    s = Session(driver)
    try:
        # Arrange
        assert s.ensure_logged_out(), "Ca này cần trạng thái đã đăng xuất"
        s.open_menu()
        s.tap_item("Log In")
        assert s.on_login_screen(), "Phải đang ở màn Login"

        # Act
        s.at("username1TV").click()
        time.sleep(0.6)
        filled_user = s.at("nameET").text
        s.at("loginBtn").click()
        s.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))
        time.sleep(0.6)
        on_products = s.exists("productRV")
        s.screenshot("TC-27-products")
        s.open_menu()
        menu = s.menu_items()
        s.screenshot("TC-27")
        s.close_menu()

        # Assert
        actual = f"Ô tên tự điền {filled_user!r}; vào Products={on_products}; menu sau đăng nhập={menu}"
        ok = on_products and "Log Out" in menu and "Log In" not in menu
        row = s.record("TC-27", actual, ok)
        assert row["passed"], f"TC-27 • {actual}"
    finally:
        s.ensure_logged_out()


# ======================= TC-28 — Tài khoản bị khóa =======================
def test_login_locked(driver):
    s = Session(driver)
    # Arrange
    assert s.ensure_logged_out()
    s.open_menu()
    s.tap_item("Log In")

    # Act
    s.at("username2TV").click()
    time.sleep(0.6)
    filled_user = s.at("nameET").text
    s.at("loginBtn").click()
    time.sleep(2.0)
    still_login = s.on_login_screen()
    errors = [e.text for e in driver.find_elements(By.ID, PKG + ":id/passwordErrorTV")]
    s.screenshot("TC-28")

    # Assert
    actual = f"Tên tự điền {filled_user!r}; vẫn ở Login={still_login}; lỗi={errors}"
    ok = still_login and any("locked out" in e.lower() for e in errors)
    row = s.record("TC-28", actual, ok)
    assert row["passed"], f"TC-28 • {actual}"


# ======================= TC-29 — Bỏ trống tên đăng nhập =======================
def test_login_empty_username(driver):
    s = Session(driver)
    # Arrange
    assert s.ensure_logged_out()
    s.open_menu()
    s.tap_item("Log In")

    # Act
    s.at("nameET").clear()
    s.at("passwordET").clear()
    s.at("loginBtn").click()
    time.sleep(1.5)
    still_login = s.on_login_screen()
    errors = [e.text for e in driver.find_elements(By.ID, PKG + ":id/nameErrorTV")]
    s.screenshot("TC-29")

    # Assert
    actual = f"Vẫn ở Login={still_login}; lỗi tên={errors}"
    ok = still_login and any("required" in e.lower() for e in errors)
    row = s.record("TC-29", actual, ok)
    assert row["passed"], f"TC-29 • {actual}"


# ======================= TC-30 — Hủy đăng xuất, giữ phiên =======================
def test_logout_cancel_keeps_session(driver):
    s = Session(driver)
    try:
        # Arrange
        s.login_valid()
        s.open_menu()
        before = s.menu_items()
        assert "Log Out" in before, f"Phải có phiên trước khi thử; menu={before}"

        # Act
        title = s.open_logout_dialog()
        message = s.dialog("message").text
        cancel = s.dialog("button2").text
        s.screenshot("TC-30-dialog")
        s.dialog("button2").click()   # CANCEL
        time.sleep(1.5)
        s.open_menu()
        after = s.menu_items()
        s.screenshot("TC-30")
        s.close_menu()

        # Assert
        actual = f"Hộp thoại {title!r}/{message!r}, nút {cancel!r}; sau hủy menu={after}"
        ok = "Log Out" in after and "Log In" not in after
        row = s.record("TC-30", actual, ok)
        assert row["passed"], f"TC-30 • {actual}"
    finally:
        s.ensure_logged_out()


# ======================= TC-31 — Xác nhận đăng xuất =======================
def test_logout_confirm_ends_session(driver):
    s = Session(driver)
    try:
        # Arrange
        s.login_valid()
        s.open_menu()
        assert "Log Out" in s.menu_items()

        # Act
        s.open_logout_dialog()
        s.dialog("button1").click()   # LOGOUT
        time.sleep(2.0)
        login_screen = s.on_login_screen()
        products = s.exists("productRV")
        s.screenshot("TC-31")
        s.open_menu()
        menu_after = s.menu_items()
        s.screenshot("TC-31-menu")
        s.close_menu()

        # Assert
        actual = f"Về màn Login={login_screen}; còn ở Products={products}; menu sau đăng xuất={menu_after}"
        ok = login_screen and not products and "Log In" in menu_after and "Log Out" not in menu_after
        row = s.record("TC-31", actual, ok)
        assert row["passed"], f"TC-31 • {actual}"
    finally:
        s.ensure_logged_out()


# ======================= TC-32 — Quay lại sau đăng xuất =======================
def test_back_after_logout(driver):
    s = Session(driver)
    try:
        # Arrange
        s.login_valid()
        s.logout_ok()
        assert s.on_login_screen(), "Phải đã đăng xuất trước khi thử Back"

        # Act
        driver.back()
        time.sleep(2.0)
        pkg_after = driver.current_package
        login_after = s.on_login_screen()
        products_after = s.exists("productRV")
        s.screenshot("TC-32-back")
        menu_after = []
        if products_after:
            s.open_menu()
            menu_after = s.menu_items()
            s.close_menu()

        # Mở lại ứng dụng để xác nhận phiên đã kết thúc thật
        s.d.activate_app(PKG)
        s.wait.until(lambda d: d.current_package == PKG and s.exists("menuIV"))
        time.sleep(0.6)
        reopened_login = s.on_login_screen()
        reopened_products = s.exists("productRV")
        s.open_menu()
        final_menu = s.menu_items()
        s.screenshot("TC-32")
        s.close_menu()

        # Assert
        actual = (f"Sau Back: pkg={pkg_after}, Login={login_after}, Products={products_after}, menu={menu_after}; "
                  f"mở lại app: Login={reopened_login}, Products={reopened_products}, menu={final_menu}")
        ok = ("Log Out" not in final_menu and "Log In" in final_menu
              and not (products_after and "Log Out" in menu_after))
        row = s.record("TC-32", actual, ok)
        assert row["passed"], f"TC-32 • {actual}"
    finally:
        s.ensure_logged_out()


# ======================= TC-33 — Menu trước đăng nhập =======================
def test_menu_before_login(driver):
    s = Session(driver)
    # Arrange
    assert s.ensure_logged_out()

    # Act
    s.open_menu()
    menu = s.menu_items()
    s.screenshot("TC-33")
    s.close_menu()

    # Assert
    actual = f"Menu khi chưa đăng nhập={menu}"
    ok = "Log In" in menu and "Log Out" not in menu
    row = s.record("TC-33", actual, ok)
    assert row["passed"], f"TC-33 • {actual}"


# ======================= TC-34 — Menu sau đăng nhập =======================
def test_menu_after_login(driver):
    s = Session(driver)
    try:
        # Arrange
        s.login_valid()

        # Act
        s.open_menu()
        menu = s.menu_items()
        s.screenshot("TC-34")
        s.close_menu()

        # Assert
        actual = f"Menu sau đăng nhập={menu}"
        ok = "Log Out" in menu and "Log In" not in menu
        row = s.record("TC-34", actual, ok)
        assert row["passed"], f"TC-34 • {actual}"
    finally:
        s.ensure_logged_out()


# ======================= TC-35 — Thanh toán khi chưa đăng nhập =======================
def test_checkout_requires_login(driver):
    s = Session(driver)
    try:
        # Arrange
        assert s.clear_cart(), "Giỏ phải rỗng trước khi chạy TC-35"
        assert s.ensure_logged_out(), "Ca này cần trạng thái chưa đăng nhập"
        s.at("productIV").click()
        time.sleep(1.5)
        driver.execute_script("mobile: swipeGesture", {
            "left": 80, "top": 300, "width": 550, "height": 900, "direction": "up", "percent": 0.85})
        s.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/cartBt"))
        s.at("cartBt").click()
        s.at("cartTV")
        s.at("cartRL").click()
        s.at("productTV")
        assert s.at("cartBt").text == "Proceed To Checkout"

        # Act
        s.at("cartBt").click()
        time.sleep(2.0)
        login_screen = s.on_login_screen()
        address_screen = s.exists("fullNameET")
        cart_badge = [e.text for e in driver.find_elements(By.ID, PKG + ":id/cartTV")]
        s.screenshot("TC-35")
        cleaned = s.clear_cart()

        # Assert
        actual = (f"Sau Proceed To Checkout: màn Login={login_screen}, form địa chỉ={address_screen}, "
                  f"huy hiệu giỏ={cart_badge}, đã dọn giỏ={cleaned}")
        ok = login_screen and not address_screen and cleaned
        row = s.record("TC-35", actual, ok)
        assert row["passed"], f"TC-35 • {actual}"
    finally:
        s.clear_cart()
        s.ensure_logged_out()
