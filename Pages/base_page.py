from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def assert_visible(self, locator_str: str):
        expect(self.page.locator(locator_str)).to_be_visible()

    def click(self, locator_str: str):
        self.page.locator(locator_str).click()

    def fill(self, locator_str: str, value: str):
        field = self.page.locator(locator_str)
        field.fill(value)
        expect(field).to_have_value(value)  # data entry assertion

    def wait_for_toast_contains(self, text: str):
        if not text:
            return
        toast = self.page.locator("[data-test='toast'], .toast, [role='status']")
        expect(toast).to_contain_text(text, timeout=10000)
