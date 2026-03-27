from typing import Generator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from tests.fixtures.test_data import (
    create_login_credentials,
    create_practice_form_data,
    create_text_box_data,
)


@pytest.fixture
def test_data():
    class Bundle:
        text_box = create_text_box_data()
        practice_form = create_practice_form_data()
        login_credentials = create_login_credentials()
        create_text_box_data = staticmethod(create_text_box_data)
        create_practice_form_data = staticmethod(create_practice_form_data)
        create_login_credentials = staticmethod(create_login_credentials)

    return Bundle()


@pytest.fixture(autouse=True)
def reset_session(context) -> Generator[None, None, None]:
    context.clear_cookies()
    yield
    context.clear_cookies()


@pytest.fixture
def api_request_context(playwright: Playwright) -> Generator[APIRequestContext, None, None]:
    ctx = playwright.request.new_context()
    yield ctx
    ctx.dispose()
