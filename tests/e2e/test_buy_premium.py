import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data.test_trainer_data import (
    TEST_CARD_NUMBER, TEST_CARD_NAME, TEST_CARD_ACTUAL,
    TEST_CARD_CVV, TEST_SECURE_CODE, TEST_PREMIUM_DAYS
)
from locators.premium_page_locators import PremiumPageLocators


def test_buy_premium(authorized_user, clear_premium):
    driver = authorized_user
    wait = WebDriverWait(driver, 10)

    driver.get("https://pokemonbattle.ru/premium")
    wait.until(EC.url_to_be("https://pokemonbattle.ru/premium"))

    days_input = wait.until(EC.element_to_be_clickable(PremiumPageLocators.days_input))
    days_input.clear()
    days_input.send_keys(str(TEST_PREMIUM_DAYS))

    buy_button = wait.until(EC.element_to_be_clickable(PremiumPageLocators.buy_premium_button))
    buy_button.click()
    wait.until(EC.url_contains("/payment/"))

    # Ввод данных карты посимвольно, типа как человек
    def slow_type(element, text, delay=0.05):
        for char in text:
            element.send_keys(char)
            time.sleep(delay)

    card_number = wait.until(EC.presence_of_element_located(PremiumPageLocators.card_number_input))
    card_number.click()
    slow_type(card_number, TEST_CARD_NUMBER)

    card_expiry = driver.find_element(*PremiumPageLocators.card_expiry_input)
    card_expiry.click()
    slow_type(card_expiry, TEST_CARD_ACTUAL)

    card_cvv = driver.find_element(*PremiumPageLocators.card_cvv_input)
    card_cvv.click()
    slow_type(card_cvv, TEST_CARD_CVV)

    card_name = driver.find_element(*PremiumPageLocators.card_name_input)
    card_name.send_keys(TEST_CARD_NAME)

    pay_button = wait.until(EC.element_to_be_clickable(PremiumPageLocators.pay_button))
    pay_button.click()

    wait.until(EC.url_contains("/payment_3ds"))

    secure_input = wait.until(EC.element_to_be_clickable(PremiumPageLocators.secure_code_input))
    secure_input.send_keys(TEST_SECURE_CODE)

    confirm_button = wait.until(EC.element_to_be_clickable(PremiumPageLocators.confirm_pay_button))
    confirm_button.click()

    wait.until(EC.url_to_be("https://pokemonbattle.ru/payment_success"))
    success_message = wait.until(EC.visibility_of_element_located(PremiumPageLocators.success_message))
    assert success_message.text == "Покупка прошла успешно"