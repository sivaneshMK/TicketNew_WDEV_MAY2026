import time
from multiprocessing import context

from playwright.sync_api import sync_playwright


def test_user_able_to_select_location():
    with (sync_playwright() as p):

        browser = p.chromium.launch(
            headless=False
        )
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://ticketnew.com")

        page.fill("input[placeholder='Search city, area or locality']", "Chennai")
        page.click("//span[text()='Chennai']")
        text = page.text_content("(//span[@class='dds-text-primary dds-text-base dds-font-medium text-center sm:dds-max-w-none dds-text-xl md:dds-text-2xl dds-text-primary dds-font-semibold'])[1]")
        print(text)
        page.screenshot(path="./screenshots/chennai_location.png")

        #page.locator("//h5[text()='Karuppu']").scroll_into_view_if_needed()
        #page.evaluate("window.scrollBy(0, 1000)")
        page.mouse.wheel(0, 1000)

        movie = page.locator("//h5[text()='Karuppu']")
        #page.keyboard.press("Enter")
        movie.wait_for(state="visible")#"attached", "detached", "hidden", "visible"
        movie.click()

        with context.expect_page() as new_window:
            page.click("i.playStoreIconV2.TNFooterTopSectionDesktop_playStoreIconV2__I9_qY")
        new_tab = new_window.value
        new_tab.wait_for_load_state("networkidle")
        print(new_tab.url)
        new_tab.click("//span[text()='Share']")
        page.bring_to_front()
        print(page.title())
        time.sleep(10)



test_user_able_to_select_location()
