from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def convert(self, locator):
        """Accepts: ('xpath', '//input'), ('css', '.btn'), ('id', 'username')"""
        by_type = locator[0].lower()
        value = locator[1]

        mapping = {
            "xpath": By.XPATH,
            "css": By.CSS_SELECTOR,
            "id": By.ID,
            "name": By.NAME,
            "class": By.CLASS_NAME,
            "tag": By.TAG_NAME,
            "link": By.LINK_TEXT,
            "plink": By.PARTIAL_LINK_TEXT
        }

        return (mapping[by_type], value)

    def find(self, locator):
        try:
            by, value = self.convert(locator)
            return self.driver.find_element(by, value)
        except Exception as e:
            raise NoSuchElementException(f"Element not found: {locator} -> {str(e)}")

    def find_all(self, locator):
        try:
            by, value = self.convert(locator)
            return self.driver.find_elements(by, value)
        except Exception as e:
            raise Exception(f"Elements not found: {locator} -> {str(e)}")

    def send_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def click(self, locator, timeout=10):
        self.wait_for_clickable(locator, timeout)
        self.find(locator).click()

    def is_displayed(self, locator):
        try:
            return self.find(locator).is_displayed()
        except:
            return False

    def get_text(self, locator):
        return self.find(locator).text

    def get_attribute(self, locator, attribute):
        return self.find(locator).get_attribute(attribute)

    def wait_for_element(self, locator, timeout=10):
        by, value = self.convert(locator)
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((by, value))
        )

    def wait_for_clickable(self, locator, timeout=10):
        by, value = self.convert(locator)
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )

    def wait_for_invisibility(self, locator, timeout=10):
        by, value = self.convert(locator)
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located((by, value))
        )

    def navigate_to(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url