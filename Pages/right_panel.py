from playwright.sync_api import expect
from .base_page import BasePage

class RightPanel(BasePage):
    PANEL = "[data-test='right-panel']"
    FIELD_TITLE = "[data-test='field-title']"
    FIELD_MESSAGE = "[data-test='field-message']"
    FIELD_TYPE_DROPDOWN = "[data-test='field-type']"
    SAVE_BTN = "[data-test='save-config']"

    def verify_and_fill_message_box(self, title: str, message: str, box_type: str = "Info"):
        self.assert_visible(self.PANEL)
        self.assert_visible(self.FIELD_TITLE)
        self.assert_visible(self.FIELD_MESSAGE)
        self.assert_visible(self.FIELD_TYPE_DROPDOWN)
        self.fill(self.FIELD_TITLE, title)
        self.fill(self.FIELD_MESSAGE, message)
        self.page.locator(self.FIELD_TYPE_DROPDOWN).click()
        self.page.locator(f"[data-test='option-{box_type}']").click()

    def save(self):
        self.click(self.SAVE_BTN)
