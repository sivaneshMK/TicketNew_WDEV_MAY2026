from pages.base_page import BasePage


class LocationPage(BasePage):

    location_search_box = "Search city, area or locality"
    location_button = "(//button[@aria-label='Chennai'])[1]"
    header_movies_option = "//div[@id='master-header']//a[text()='{}']"


    def search_location(self, location):
        self.get_element_by_placeholder(self.location_search_box).fill(location)
        self.page.locator(self.location_button).click()
    def mouse_over_on_tabs(self, tab_name):
        print(self.header_movies_option.format(tab_name))
        self.page.locator(self.header_movies_option.format(tab_name)).hover()

    def click_on_header_tabs(self, tab_name):
        self.page.locator(self.header_movies_option.format(tab_name)).click()
