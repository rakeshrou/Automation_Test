from playwright.sync_api import expect
from .base_page import BasePage

class AutomationPage(BasePage):
    CREATE_DROPDOWN = "[data-test='create-dropdown']"
    CREATE_TASK_BOT = "[data-test='create-task-bot']"
    CREATE_FORM = "[data-test='create-form']"
    NAME_INPUT = "[data-test='entity-name']"
    DESC_INPUT = "[data-test='entity-description']"
    CREATE_BTN = "[data-test='create-entity']"
    CANVAS = "[data-test='canvas']"
    ACTIONS_SEARCH = "[data-test='actions-search']"
    ACTION_ITEM = "[data-test='action-Message Box']"

    def start_task_bot(self, name: str, description: str):
        self.click(self.CREATE_DROPDOWN)
        self.click(self.CREATE_TASK_BOT)
        self.assert_visible(self.NAME_INPUT)
        self.fill(self.NAME_INPUT, name)
        self.fill(self.DESC_INPUT, description)
        self.click(self.CREATE_BTN)
        expect(self.page.locator(self.CANVAS)).to_be_visible()

    def start_form(self, name: str, description: str):
        self.click(self.CREATE_DROPDOWN)
        self.click(self.CREATE_FORM)
        self.assert_visible(self.NAME_INPUT)
        self.fill(self.NAME_INPUT, name)
        self.fill(self.DESC_INPUT, description)
        self.click(self.CREATE_BTN)
        expect(self.page.locator(self.CANVAS)).to_be_visible()

    def add_message_box_action(self):
        self.fill(self.ACTIONS_SEARCH, "Message Box")
        self.page.locator(self.ACTION_ITEM).dblclick()
