import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://ticketnew.com/movies")
    page.get_by_role("textbox", name="Search city, area or locality").click()
    page.get_by_role("textbox", name="Search city, area or locality").fill("chennai")
    page.get_by_role("button", name="Chennai").click()
    expect(page.locator("section")).to_match_aria_snapshot("- text: Now Showing in Chennai")
    page.get_by_role("link", name="New Release Drishyam 3 (2026").click()
    page.get_by_test_id("children").get_by_text("Tamil").click()
    page.get_by_test_id("button").click()
    expect(page.locator("#toScrollClientHeight")).to_match_aria_snapshot("- heading /Drishyam 3 \\(\\d+\\)/ [level=1]")
    page.get_by_role("button", name="filter", exact=True).click()
    page.get_by_test_id("children").get_by_text("Showtime").click()
    page.get_by_text("Evening").click()
    page.get_by_role("button", name="View 3 shows").click()
    page.get_by_role("button", name="Friday22").click()
    page.get_by_role("button", name=":50 PM D-LOUNGE 4K").click()
    page.get_by_role("button", name="available seat, class CORPORATE, row CB, column 6, price").click()
    page.get_by_role("button", name="available seat, class CORPORATE, row CB, column 7, price").click()
    page.get_by_role("button", name="available seat, class CORPORATE, row CE, column 6, price").click()
    page.get_by_role("button", name="available seat, class CORPORATE, row CE, column 7, price").click()
    page.get_by_label("selected class CORPORATE, row CB, column 6 price").click()
    page.get_by_label("selected class CORPORATE, row CB, column 7 price").click()
    page.get_by_test_id("button").click()
    expect(page.locator("body")).to_match_aria_snapshot("- text: Enter your mobile number")
    page.get_by_role("button", name="Continue").click()
    expect(page.get_by_role("paragraph")).to_match_aria_snapshot("- paragraph: Please enter a valid mobile number.")

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)