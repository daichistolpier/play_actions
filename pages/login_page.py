from playwright.sync_api import Page

class SwagLabs:
    def __init__(self, page: Page) -> Page:
        self.page = page
        self.page.goto("https://www.saucedemo.com/")
    def login(self, uname, pwd) -> Page:
        uname_input = self.page.get_by_placeholder("Username")
        pwd_input = self.page.get_by_placeholder("Password")

        uname_input.fill(uname)
        pwd_input.fill(pwd)

        login_btn = self.page.get_by_role("button", name = "Login")
        login_btn.click()

    



    