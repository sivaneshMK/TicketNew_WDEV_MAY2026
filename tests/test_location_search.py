import time

from pages.location_page import LocationPage


def test_location_search(page_fixture):
    page_fixture.goto("https://ticketnew.com/")
    location_page = LocationPage(page_fixture)
    location_page.search_location("Chennai")
    location_page.mouse_over_on_tabs("Theatres")
    location_page.click_on_header_tabs("Orders")
    time.sleep(10)

def test_location(page_fixture):
    page_fixture.goto("https://ticketnew.com/")
    location_page = LocationPage(page_fixture)
    location_page.search_location("Chennai")
    location_page.mouse_over_on_tabs("Theatres")
    location_page.click_on_header_tabs("Orders")
    time.sleep(10)

def test_place_search(page_fixture):
    page_fixture.goto("https://ticketnew.com/")
    location_page = LocationPage(page_fixture)
    location_page.search_location("Chennai")
    location_page.mouse_over_on_tabs("Theatres")
    location_page.click_on_header_tabs("Orders")
    time.sleep(10)