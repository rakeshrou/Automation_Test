import pytest
from playwright.sync_api import expect
from utils.helpers import env
from pages.automation_page import AutomationPage
from pages.right_panel import RightPanel
from pages.task_bot_page import TaskBotPage
from pages.base_page import BasePage

pytestmark = pytest.mark.ui

def test_create_message_box_task(go_to_automation):
    page = go_to_automation
    automation = AutomationPage(page)
    right = RightPanel(page)
    task = TaskBotPage(page)

    automation.start_task_bot(name="Auto Task - Message Box", description="Created by Playwright test")

    automation.add_message_box_action()
    right.verify_and_fill_message_box(title="Heads up!", message="This is a message box.", box_type="Info")
    right.save()
    task.save()
    confirm_text = env("TASK_CREATE_CONFIRM_TEXT", "Task created")
    BasePage(page).wait_for_toast_contains(confirm_text)
    expect(page.locator("[data-test='node-Message Box']")).to_be_visible()
