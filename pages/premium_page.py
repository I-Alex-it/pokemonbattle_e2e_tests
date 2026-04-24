import time
import allure
from locators.premium_page_locators import PremiumPageLocators
from pages.base_page import BasePage


class PremiumPage(BasePage):
    URL = "https://pokemonbattle.ru/premium"

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открываем страницу премиума")
    def open_page(self):
        self.open(self.URL)

    @allure.step("Выбираем количество дней")
    def select_days(self, days: int):
        days_input = self.check_clickable(PremiumPageLocators.days_input)
        days_input.clear()
        days_input.send_keys(str(days))

    @allure.step("Нажимаем кнопку 'Перейти к оплате'")
    def click_buy_premium(self):
        buy_button = self.check_clickable(PremiumPageLocators.buy_premium_button)
        buy_button.click()
        self.wait.until(lambda d: "/payment/" in d.current_url)

    @allure.step("Заполняем форму оплаты")
    def fill_payment_form(self, card_number, expiry, cvv, name):
        # Номер карты — через execute_script
        card_number_field = self.check_clickable(PremiumPageLocators.card_number_input)
        self.driver.execute_script("arguments[0].value = arguments[1];", card_number_field, card_number)
        self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));",
                                   card_number_field)
        time.sleep(0.5)  # ждём валидацию номера

        # Срок — через send_keys
        expiry_field = self.driver.find_element(*PremiumPageLocators.card_expiry_input)
        expiry_field.clear()
        expiry_field.send_keys(expiry)
        time.sleep(0.3)  # ждём валидацию срока

        # CVV — через send_keys
        cvv_field = self.driver.find_element(*PremiumPageLocators.card_cvv_input)
        cvv_field.clear()
        cvv_field.send_keys(cvv)
        time.sleep(0.3)  # ждём валидацию CVV

        # Имя
        name_field = self.driver.find_element(*PremiumPageLocators.card_name_input)
        name_field.send_keys(name)


    # def fill_payment_form(self, card_number, expiry, cvv, name):
    #     def slow_type(element, text, delay=0.05):
    #         for char in text:
    #             element.send_keys(char)
    #             time.sleep(delay)
    #
    #     card_number_field = self.check_clickable(PremiumPageLocators.card_number_input)
    #     slow_type(card_number_field, card_number)
    #
    #     expiry_field = self.driver.find_element(*PremiumPageLocators.card_expiry_input)
    #     slow_type(expiry_field, expiry)
    #
    #     cvv_field = self.driver.find_element(*PremiumPageLocators.card_cvv_input)
    #     slow_type(cvv_field, cvv)
    #
    #     name_field = self.driver.find_element(*PremiumPageLocators.card_name_input)
    #     name_field.send_keys(name)

    @allure.step("Нажимаем кнопку 'Оплатить'")
    def click_pay(self):
        pay_button = self.check_clickable(PremiumPageLocators.pay_button)
        pay_button.click()
        self.wait.until(lambda d: "/payment_3ds" in d.current_url)

    @allure.step("Проходим 3DS верификацию")
    def submit_3ds(self, secure_code: str):
        secure_input = self.check_clickable(PremiumPageLocators.secure_code_input)
        secure_input.send_keys(secure_code)

        confirm_button = self.check_clickable(PremiumPageLocators.confirm_pay_button)
        confirm_button.click()
        self.wait.until(lambda d: d.current_url == "https://pokemonbattle.ru/payment_success")

    @allure.step("Проверяем сообщение об успешной покупке")
    def check_success_message(self):
        success_msg = self.check_visible(PremiumPageLocators.success_message)
        assert success_msg.text == "Покупка прошла успешно"

    @allure.step("Открываем настройки премиума")
    def open_premium_settings(self):
        premium_icon = self.check_clickable(PremiumPageLocators.open_premium_settings)
        premium_icon.click()

    @allure.step("Отменяем подписку")
    def cancel_subscription(self):
        cancel_btn = self.check_clickable(PremiumPageLocators.cancel_premium_first)
        cancel_btn.click()
        confirm_btn = self.check_clickable(PremiumPageLocators.cancel_premium_confirm)
        confirm_btn.click()

    @allure.step("Проверяем сообщение об отмене")
    def check_cancel_message(self):
        cancel_msg = self.check_visible(PremiumPageLocators.cancel_success_message)
        assert cancel_msg.text == "Вы отменили подписку :("