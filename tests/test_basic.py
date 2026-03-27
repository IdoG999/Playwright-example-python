from playwright.sync_api import Page, expect

from pages import ButtonsPage, TextBoxPage


def test_text_box_fill_and_submit(page: Page, test_data) -> None:
    text_box_page = TextBoxPage(page)
    text_box_page.goto()
    data = test_data.text_box
    text_box_page.fill_form(data)
    text_box_page.submit()

    expect(text_box_page.output).to_be_visible()
    expect(text_box_page.output).to_contain_text(data.full_name)
    expect(text_box_page.output).to_contain_text(data.email)
    expect(text_box_page.output).to_contain_text(data.current_address)
    expect(text_box_page.output).to_contain_text(data.permanent_address)


def test_buttons_single_click(page: Page) -> None:
    buttons_page = ButtonsPage(page)
    buttons_page.goto()
    buttons_page.click_dynamic()
    expect(buttons_page.dynamic_click_message).to_be_visible()


def test_buttons_double_click(page: Page) -> None:
    buttons_page = ButtonsPage(page)
    buttons_page.goto()
    buttons_page.double_click()
    expect(buttons_page.double_click_message).to_be_visible()


def test_buttons_right_click(page: Page) -> None:
    buttons_page = ButtonsPage(page)
    buttons_page.goto()
    buttons_page.right_click()
    expect(buttons_page.right_click_message).to_be_visible()
