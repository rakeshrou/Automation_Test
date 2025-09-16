from playwright.sync_api import expect
from .base_page import BasePage

class FormBuilderPage(BasePage):
    TOOL_TEXTBOX = "[data-test='tool-textbox']"
    TOOL_FILE = "[data-test='tool-file']"
    CANVAS = "[data-test='canvas']"
    PROPERTIES_PANEL = "[data-test='right-panel']"
    TEXTBOX_ON_CANVAS = "[data-test='canvas-textbox']"
    FILE_ON_CANVAS = "[data-test='canvas-file']"
    TEXTBOX_INPUT = "[data-test='textbox-input']"
    FILE_INPUT = "[data-test='file-input']"
    SAVE_BTN = "[data-test='save-form']"

    def drag_tools_to_canvas(self):
        self.page.locator(self.TOOL_TEXTBOX).drag_to(self.page.locator(self.CANVAS))
        self.page.locator(self.TOOL_FILE).drag_to(self.page.locator(self.CANVAS))
        expect(self.page.locator(self.TEXTBOX_ON_CANVAS)).to_be_visible()
        expect(self.page.locator(self.FILE_ON_CANVAS)).to_be_visible()

    def verify_right_panel_interactions(self):
        self.page.locator(self.TEXTBOX_ON_CANVAS).click()
        expect(self.page.locator(self.PROPERTIES_PANEL)).to_be_visible()
        self.page.locator(self.FILE_ON_CANVAS).click()
        expect(self.page.locator(self.PROPERTIES_PANEL)).to_be_visible()

    def type_in_textbox(self, text: str):
        self.page.locator(self.TEXTBOX_ON_CANVAS).click()
        self.page.locator(self.TEXTBOX_INPUT).fill(text)
        expect(self.page.locator(self.TEXTBOX_INPUT)).to_have_value(text)

    def upload_file(self, path: str):
        self.page.locator(self.FILE_ON_CANVAS).click()
        self.page.set_input_files(self.FILE_INPUT, path)

    def save(self):
        self.click(self.SAVE_BTN)
