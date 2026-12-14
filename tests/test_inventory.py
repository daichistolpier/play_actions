from playwright.sync_api import sync_playwright, Page, expect
from pages.login_page import SwagLabs

def test_count_inventory_list(page: Page):
    login_page = SwagLabs(page)
    login_page.login(uname="standard_user", pwd="secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    list_items = page.locator(".inventory_item")
    expect(list_items).to_have_count(7)



