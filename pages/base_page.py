from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    URL = None

    def __init__(self, driver, timeout=5):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def open_page(self):
        if not self.URL:
            raise Exception("self.URL is not set!")
        self.open(self.URL)

    def find(self, by_locator):
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def check_visible(self, by_locator):
        target_element = self.wait.until(EC.visibility_of_element_located(by_locator))
        assert target_element.is_displayed(), f"Элемент по локатору {by_locator} не видим!"
        return target_element

    def find_all_visible_elements(self, by_locator):
        return self.wait.until(EC.visibility_of_all_elements_located(by_locator))

    def check_clickable(self, by_locator, element_name="Элемент"):
        try:
            return self.wait.until(EC.element_to_be_clickable(by_locator))
        except Exception:
            assert False, f"{element_name} по локатору {by_locator} не является кликабельным!"

    def click(self, by_locator):
        elem = self.find(by_locator)
        elem.click()
        return elem

    def type(self, by_locator, text: str):
        elem = self.find(by_locator)
        elem.clear()
        elem.send_keys(text)
        return elem