import pytest

from utility.browser_manager import BrowserManager


@pytest.fixture(scope="function")
def page_fixture(browser):
    #browser = BrowserManager()

    context = browser.new_contxt()
    page = context.new_page()

    yield page
    browser.close()