import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from pages.premium_page import PremiumPage
from locators.premium_page_locators import PremiumPageLocators
from data.test_trainer_data import (
    TEST_CARD_NUMBER, TEST_CARD_NAME, TEST_CARD_ACTUAL,
    TEST_CARD_CVV, TEST_SECURE_CODE, TEST_PREMIUM_DAYS
)

# Неверные данные для тестов
INVALID_CARD_NUMBER = "1234567890123456"
INVALID_EXPIRY = "99/99"


@allure.title("Скриншоты формы оплаты Премиума")
@allure.tag("PremiumPage")
class TestPaymentFormScreenshot:

    @allure.title("Пустая форма оплаты")
    def test_empty_payment_form(self, authorized_user, screenshot_test):
        driver = authorized_user
        premium_page = PremiumPage(driver)

        premium_page.open_page()
        premium_page.select_days(TEST_PREMIUM_DAYS)
        premium_page.click_buy_premium()

        # Скриншот пустой формы
        screenshot_test(
            driver,
            element=PremiumPageLocators.PAYMENT_FORM,
        )

    @allure.title("Заполненная форма (верные данные)")
    def test_valid_payment_form(self, authorized_user, screenshot_test):
        driver = authorized_user
        premium_page = PremiumPage(driver)

        premium_page.open_page()
        premium_page.select_days(TEST_PREMIUM_DAYS)
        premium_page.click_buy_premium()

        premium_page.fill_payment_form(
            TEST_CARD_NUMBER, TEST_CARD_ACTUAL, TEST_CARD_CVV, TEST_CARD_NAME
        )
        premium_page.remove_focus()

        screenshot_test(
            driver,
            element=PremiumPageLocators.PAYMENT_FORM,
        )

    @allure.title("Неверный номер карты")
    def test_invalid_card_number(self, authorized_user, screenshot_test):
        driver = authorized_user
        premium_page = PremiumPage(driver)

        premium_page.open_page()
        premium_page.select_days(TEST_PREMIUM_DAYS)
        premium_page.click_buy_premium()

        ## Вводим неверный номер карты
        card_number_field = driver.find_element(*PremiumPageLocators.card_number_input)
        card_number_field.send_keys(INVALID_CARD_NUMBER)

        # Ждём появления ошибки
        premium_page.wait.until(
            EC.visibility_of_element_located(PremiumPageLocators.CARD_NUMBER_ERROR)
        )
        card_number_field = driver.find_element(*PremiumPageLocators.card_number_input)
        card_number_field.send_keys(INVALID_CARD_NUMBER)

        premium_page.remove_focus()

        screenshot_test(
            driver,
            element=PremiumPageLocators.PAYMENT_FORM,
        )

    @allure.title("Неверный срок карты")
    def test_invalid_expiry(self, authorized_user, screenshot_test):
        driver = authorized_user
        premium_page = PremiumPage(driver)

        premium_page.open_page()
        premium_page.select_days(TEST_PREMIUM_DAYS)
        premium_page.click_buy_premium()

        # Вводим неверный срок
        expiry_field = driver.find_element(*PremiumPageLocators.card_expiry_input)
        expiry_field.send_keys(INVALID_EXPIRY)

        # Ждём ошибку
        premium_page.wait.until(EC.visibility_of_element_located(PremiumPageLocators.EXPIRY_ERROR))

        premium_page.remove_focus()


        screenshot_test(
            driver,
            element=PremiumPageLocators.PAYMENT_FORM
        )