import logging
import re
from typing import Generator

import pytest
from playwright.sync_api import Page, expect

from pages import LoginPage

logger = logging.getLogger(__name__)


@pytest.fixture(autouse=True)
def _login_navigate_before_each(page: Page) -> Generator[None, None, None]:
    page.goto("/practice/login")
    yield


@pytest.fixture(scope="module", autouse=True)
def _login_suite_after_all() -> Generator[None, None, None]:
    yield
    logger.info("login test module finished")


def test_login_invalid_credentials(page: Page, test_data) -> None:
    login_page = LoginPage(page)
    creds = test_data.login_credentials
    login_page.fill_credentials(creds)
    login_page.login()

    expect(login_page.error_message).to_contain_text(
        re.compile(r"Invalid username or password", re.IGNORECASE)
    )


def test_login_new_user_navigates_to_register(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.goto_demo_qa()
    login_page.click_new_user()

    expect(page).to_have_url(re.compile(r"/register"))
    expect(login_page.back_to_login_link).to_be_visible(timeout=5000)
