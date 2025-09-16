import re
import pytest
from playwright.sync_api import expect
from utils.helpers import env
from pages.automation_page import AutomationPage
from pages.form_builder_page import FormBuilderPage
from pages.base_page import BasePage

pytestmark = pytest.mark.ui

def test_form_with_text_and_upload(go_to_automation, shared_file_path):
    page = go_to_automation
    automation = AutomationPage(page)
    form = FormBuilderPage(page)

    # 1-4: Create Form
    automation.start_form(name="Upload Form - Auto", description="Form built by Playwright test")

    # 5: Drag & drop Textbox and File Upload
    form.drag_tools_to_canvas()

    # 6: Verify right panel interactivity for each element
    form.verify_right_panel_interactions()

    # 7: Enter text and upload a document (wait for backend response)
    form.type_in_textbox("Sample text typed by automation")
    upload_re = env("UPLOAD_ENDPOINT_REGEX", "/upload")
    with page.expect_response(re.compile(upload_re)) as upload_info:
        form.upload_file(shared_file_path)
    resp = upload_info.value
    assert resp.ok, f"Upload API returned non-OK status: {resp.status}"

    # 8: Save and verify document uploaded successfully
    form.save()
    confirm_text = env("FORM_SAVE_CONFIRM_TEXT", "Saved")
    BasePage(page).wait_for_toast_contains(confirm_text)

    # UI shows uploaded file name somewhere near the control
    expect(page.locator("[data-test='file-uploaded-name']")).to_be_visible()
