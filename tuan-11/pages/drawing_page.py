"""Page Object cho màn hình vẽ (DrawingPage)."""

from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators import DrawingLocators
from pages.base_page import BasePage


class DrawingPage(BasePage):
    """Đóng gói thao tác vẽ nét bằng ActionBuilder/dragGesture, chụp canvas và xử lý alert SAVE."""

    def wait_loaded(self, timeout: int = 20):
        self.wait_visible(DrawingLocators.SCREEN, timeout=timeout)
        self.wait_visible(DrawingLocators.CANVAS_WEBVIEW, timeout=timeout)
        return self

    def get_canvas(self):
        return self.wait_visible(DrawingLocators.CANVAS_WEBVIEW, timeout=20)

    def draw_stroke_with_action_builder(self) -> tuple[bytes, bytes]:
        """Vẽ 1 nét chéo bằng ActionBuilder + PointerInput (touch) và trả về (ảnh trước, ảnh sau)."""
        canvas = self.get_canvas()
        truoc = canvas.screenshot_as_png

        ngon_tay = PointerInput(interaction.POINTER_TOUCH, "touch")
        actions = ActionBuilder(self.driver, mouse=ngon_tay)
        actions.pointer_action.move_to(canvas, -200, -250)
        actions.pointer_action.pointer_down()
        actions.pointer_action.move_to(canvas, 200, 150)
        actions.pointer_action.pointer_up()
        actions.perform()

        WebDriverWait(self.driver, 10).until(lambda _d: canvas.screenshot_as_png != truoc)
        return truoc, canvas.screenshot_as_png

    def draw_stroke_with_drag_gesture(self) -> tuple[bytes, bytes]:
        """Vẽ 1 nét bằng lệnh 'mobile: dragGesture' theo tọa độ động của khung canvas."""
        canvas = self.get_canvas()
        truoc = canvas.screenshot_as_png
        rect = canvas.rect
        self.driver.execute_script(
            "mobile: dragGesture",
            {
                "startX": int(rect["x"] + rect["width"] * 0.25),
                "startY": int(rect["y"] + rect["height"] * 0.35),
                "endX": int(rect["x"] + rect["width"] * 0.75),
                "endY": int(rect["y"] + rect["height"] * 0.55),
                "speed": 900,
            },
        )
        WebDriverWait(self.driver, 10).until(lambda _d: canvas.screenshot_as_png != truoc)
        return truoc, canvas.screenshot_as_png

    def clear_canvas(self):
        canvas = self.get_canvas()
        truoc = canvas.screenshot_as_png
        self.click(DrawingLocators.CLEAR_BUTTON, timeout=15)
        return truoc

    def save_and_accept_alert(self) -> str:
        """Bấm SAVE, tự chấp nhận hộp thoại quyền nếu có, rồi trả về nội dung alert lưu thành công."""
        self.click(DrawingLocators.SAVE_BUTTON, timeout=15)
        WebDriverWait(self.driver, 15).until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        noi_dung = alert.text
        if "Allow" in noi_dung or "access" in noi_dung.lower():
            alert.accept()
            WebDriverWait(self.driver, 15).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            noi_dung = alert.text
        alert.accept()
        WebDriverWait(self.driver, 10).until(lambda d: not EC.alert_is_present()(d))
        return noi_dung
