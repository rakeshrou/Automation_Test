from .base_page import BasePage

class Sidebar(BasePage):
    AUTOMATION_MENU = "[data-test='menu-automation']"

    def go_to_automation(self):
        self.assert_visible(self.AUTOMATION_MENU)
        self.click(self.AUTOMATION_MENU)
