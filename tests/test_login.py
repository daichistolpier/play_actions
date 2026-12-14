import pytest_playwright
from playwright.sync_api import sync_playwright, Page, expect
from pages.login_page import SwagLabs
import pytest
import re

@pytest.mark.parametrize(
        ("uname", "pwd"),
        (
            ("standard_user", "secret_sauce"),
            ("problem_user", "secret_sauce")

        ),
        ids=["standard-user", "problem-user"]
)
def test_successful_login(page: Page, uname, pwd):
    login_page  = SwagLabs(page)
    login_page.login(uname= uname, pwd = pwd)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect( page.locator("[data-test = 'inventory-container']")).to_be_visible()



@pytest.mark.parametrize(
        ("uname", "pwd"),
        (
            ("standard_user", ""),
            ("standard_user", "secret_saucer"),
            ("locked_out_user", "secret_sauce"),
            ("", "secret_sauced"),
        ),
        ids=["blank-pwd", "wrong-pwd", "locked-out-user", "blank-uname"]
)
def test_failed_login(page: Page, uname, pwd):
    login_page = SwagLabs(page)
    login_page.login(uname=uname, pwd = pwd)
    data_error = page.get_by_role("alert")
    expect(data_error).to_be_visible()
    expect(data_error).to_contain_text(
        re.compile(r"epic sadface", re.IGNORECASE)
    )
    expect( page.locator("#inventory_container")).not_to_be_visible()
    # expect( page.locator("#inventory_container")).to_be_visible()
    
    

    

