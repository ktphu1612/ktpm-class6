from .base_page import BasePage


class RatingPage(BasePage):
    SUBMISSION_MESSAGE = "sortTV"
    CLOSE_BUTTON = "closeBt"

    def submit_stars(self, stars):
        self.click_id(f"start{stars}IV")
        return self.text_of(self.SUBMISSION_MESSAGE)

    def close_dialog(self):
        self.click_id(self.CLOSE_BUTTON)


class WebViewPage(BasePage):
    URL_FIELD = "urlET"
    GO_BUTTON = "goBtn"

    def wait_until_loaded(self):
        return self.wait_for_id(self.URL_FIELD)

    def navigate_to(self, url):
        field = self.wait_for_id(self.URL_FIELD)
        field.clear()
        if url:
            field.send_keys(url)
        self.click_id(self.GO_BUTTON)


class GeoLocationPage(BasePage):
    START_BUTTON = "startBtn"
    STOP_BUTTON = "stopBtn"
    LATITUDE = "latitudeTV"
    LONGITUDE = "longitudeTV"

    def start(self):
        self.click_id(self.START_BUTTON)

    def stop(self):
        self.click_id(self.STOP_BUTTON)

    def coordinates(self):
        return self.text_of(self.LATITUDE), self.text_of(self.LONGITUDE)
