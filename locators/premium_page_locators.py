from selenium.webdriver.common.by import By


class PremiumPageLocators:
    # Шаг 1: выбор дней
    days_input = (By.XPATH, '//input[@type="number"]')
    buy_premium_button = (By.XPATH, '//button[@id="buy-premium"]')

    # Шаг 2: форма оплаты
    card_number_input = (By.XPATH, '//label[text()="Номер"]/following-sibling::input')
    card_expiry_input = (By.XPATH, '//label[text()="Срок"]/following-sibling::input')
    card_cvv_input = (By.XPATH, '//label[text()="Код"]/following-sibling::input')
    card_name_input = (By.XPATH, '//label[text()="Имя"]/following-sibling::input')
    pay_button = (By.XPATH, '//button[@type="submit" and text()="Оплатить"]')

    # Шаг 3: 3DS верификация
    secure_code_input = (By.XPATH, '//input[@class="style_1_base_input threeds_number"]')
    confirm_pay_button = (By.XPATH, '//button[@type="submit" and text()="Оплатить"]')

    # Шаг 4: сообщение об успехе
    success_message = (By.XPATH, '//h3[text()="Покупка прошла успешно"]')

    # Отмена премиума
    open_premium_settings = (By.XPATH, '//div[@data-qa="premium"]')
    cancel_premium_first = (By.XPATH, '//button[@id="cancel-premium"]')
    cancel_premium_confirm = (By.XPATH, '//button[@id="cancel-go-premium"]')
    cancel_success_message = (By.XPATH, '//div[text()="Вы отменили подписку :("]')