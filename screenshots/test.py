import re
from playwright.sync_api import Page, expect, sync_playwright


def test_example(page: Page) -> None:
    page.goto("https://ticketnew.com/movies")
    page.get_by_role("button", name="Chennai").click()
    page.goto("https://ticketnew.com/movies/chennai")
    page.get_by_role("button", name="Chennai").click()
    page.get_by_role("button", name="Bengaluru").click()
    page.get_by_role("button", name="Bengaluru").click()
    page.get_by_role("button", name="Chennai").click()
    page.locator(".swiper-pagination-bullet").first.click()
    page.get_by_role("link", name="Pati Patni Aur Woh Do UA16+ | Comedy, Romance In Prayagraj, a marriage that").get_by_label("Book now").click()
    page.get_by_role("button", name="View details").click()
    page.get_by_alt_text("Sara Ali Khan").click()
    page.get_by_alt_text("Sara Ali Khan").click()
    page.locator("#headerCon").get_by_text("Cast").click()
    page.get_by_alt_text("Rakul Preet Singh").click()
    page.get_by_text("Rakul Preet Singh", exact=True).click()

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    test_example(page)