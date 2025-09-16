from .base_page import BasePage

class TaskBotPage(BasePage):
    SAVE_BTN = "[data-test='save-task']"

    def save(self):
        self.click(self.SAVE_BTN)
