from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Input fields
        self.username_locator = ("xpath", "//input[@name='username']")
        self.password_locator = ("xpath", "//input[@name='password']")
        
        # Buttons
        self.login_button_locator = ("xpath", "//button[@type='submit']")
        self.forgot_button_locator = ("xpath", '//div/p[@class="oxd-text oxd-text--p orangehrm-login-forgot-header"]')
        self.reset_password_locator = ("xpath", '//button[@class="oxd-button oxd-button--large oxd-button--secondary orangehrm-forgot-password-button orangehrm-forgot-password-button--reset"]')
        #self.user_profile_locator = ("xpath", '//span[@class="oxd-userdropdown-tab"]')
        #self.logout_button_locator = ("xpath", '//ul/li[4]/a[@class="oxd-userdropdown-link"]')  
        # Error messages
        self.login_error_locator = ("xpath", "//div[@class='oxd-alert oxd-alert--error']")
        self.username_error_locator = ("xpath", '//span[@class="oxd-text oxd-text--span oxd-input-field-error-message oxd-input-group__message"]')
        self.password_error_locator = ("xpath", '//span[@class="oxd-text oxd-text--span oxd-input-field-error-message oxd-input-group__message"]')
        
        # Reset password page
        self.reset_heading_locator = ("xpath", '//h6[@class="oxd-text oxd-text--h6 orangehrm-forgot-password-title"]')
        self.reset_message_locator = ("xpath", '//p[@class="oxd-text oxd-text--p"]')
        self.reset_password_success_message_locator = ("xpath", '//h6[@class="oxd-text oxd-text--h6 orangehrm-forgot-password-title"]')  # Adjust if needed

        #validation
        #self.dashboard_locator = ("xpath", "//h6[@class='oxd-text oxd-text--h6 oxd-topbar-header-breadcrumb-module']")
        self.login_page_locator = ("xpath", "//h5[@class='oxd-text oxd-text--h5 orangehrm-login-title']")
    # Actions
    def enter_username(self, username):
        self.wait_for_element(self.username_locator)
        self.send_text(self.username_locator, username)

    def enter_password(self, password):
        self.wait_for_element(self.password_locator)
        self.send_text(self.password_locator, password)

    def click_login_button(self):
        self.click(self.login_button_locator)

    def click_forgot_password(self):
        self.click(self.forgot_button_locator)

    def click_reset_password(self):
        self.click(self.reset_password_locator)
    
    def click_user_profile(self):
        self.click(self.user_profile_locator)

    def click_logout(self):
        self.click(self.logout_button_locator)

    # Validations
    def has_invalid_login_error(self):
        return self.is_displayed(self.login_error_locator)

    def has_username_error(self):
        return self.is_displayed(self.username_error_locator)

    def has_password_error(self):
        return self.is_displayed(self.password_error_locator)

    def is_reset_heading_displayed(self):
        return self.is_displayed(self.reset_heading_locator)

    def is_reset_message_displayed(self):
        return self.is_displayed(self.reset_message_locator)

    def is_reset_page_displayed(self):
        return self.is_reset_heading_displayed() and self.is_reset_message_displayed()

    def get_reset_password_success_message(self, timeout=10):
        by, value = self.convert(self.reset_password_success_message_locator)
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((by, value)))
        return element.is_displayed()

    
    #def is_dashboard_loaded(self):
     #   retur self.is_displayed(self.dashboard_locator)
    
    #def is_logged_out(self):
     #   self.click_user_profile()
      #  self.click_logout()
       # return self.is_displayed(self.login_page_locator)
    