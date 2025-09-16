from playwright.sync_api import Page, expect
from .base_page import BasePage

class LoginPage(BasePage):
    USERNAME = "[data-test='login-username']"
    PASSWORD = "[data-test='login-password']"
    SUBMIT = "[data-test='login-submit']"

    def goto(self, base_url: str):
        self.page.goto(base_url, wait_until='networkidle')

    def login(self, username: str, password: str):
        self.assert_visible(self.USERNAME)
        self.assert_visible(self.PASSWORD)
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)
        expect(self.page.locator("[data-test='sidebar']")).to_be_visible()
