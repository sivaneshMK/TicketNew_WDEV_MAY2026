class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, locator):
        self.page.locator(locator).click()

    def get_element_by_placeholder(self, value):
        return self.page.get_by_placeholder(value)

    def enter_text(self, locator, text):
        self.page.locator(locator).fill(text)