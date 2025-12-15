from pages.base_page import BasePage

class DashboardPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Reuse locators from your code
        self.dashboard_locator = ("xpath", "//h6[@class='oxd-text oxd-text--h6 oxd-topbar-header-breadcrumb-module']")
        self.user_profile_locator = ("xpath", '//span[@class="oxd-userdropdown-tab"]')
        self.logout_button_locator = ("xpath", '//ul/li[4]/a[@class="oxd-userdropdown-link"]')

    # ---------- Validations ----------
    def is_dashboard_loaded(self):
        """Check if dashboard page is displayed after login."""
        return self.is_displayed(self.dashboard_locator)

    # ---------- Actions ----------
    
    def is_logged_out(self):
        self.click_user_profile()
        self.click_logout()
        return self.is_displayed(self.login_page_locator)
    
    def click_user_profile(self):
        self.click(self.user_profile_locator)

    def click_logout(self):
        self.click(self.logout_button_locator)