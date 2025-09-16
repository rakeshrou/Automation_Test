import os, pathlib
import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page
from utils.helpers import env
from pages.login_page import LoginPage
from pages.sidebar import Sidebar

load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    url = env("BASE_URL")
    if not url:
        pytest.skip("BASE_URL not configured. Set BASE_URL in .env to run UI tests.")
    return url

@pytest.fixture(scope="session")
def credentials():
    user = env("USERNAME")
    pwd = env("PASSWORD")
    if not user or not pwd:
        pytest.skip("USERNAME/PASSWORD not configured in .env")
    return user, pwd

@pytest.fixture(scope="session")
def shared_file_path():
    p = env("SHARED_FILE", "assets/sample_upload.txt")
    p = pathlib.Path(p)
    if not p.is_absolute():
        p = pathlib.Path(__file__).parent / p
    return str(p)

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1366, "height": 900},
        "ignore_https_errors": True
    }

@pytest.fixture(scope="function", autouse=False)
def logged_in_page(page: Page, base_url, credentials):
    login = LoginPage(page)
    login.goto(base_url)
    login.login(*credentials)
    return page

@pytest.fixture
def go_to_automation(logged_in_page: Page):
    sidebar = Sidebar(logged_in_page)
    sidebar.go_to_automation()
    return logged_in_page
