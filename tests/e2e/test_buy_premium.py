import time

import allure
from data.test_trainer_data import (
    TEST_CARD_NUMBER, TEST_CARD_NAME, TEST_CARD_ACTUAL,
    TEST_CARD_CVV, TEST_SECURE_CODE, TEST_PREMIUM_DAYS
)
from pages.premium_page import PremiumPage
from data.test_trainer_data import TEST_TRAINER_ID
from pages.trainer_page import TrainerPage

@allure.title("Покупка Премиума")
@allure.tag("Premium")
def test_buy_premium(authorized_user, clear_premium):
    driver = authorized_user
    premium_page = PremiumPage(driver)
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)

    premium_page.open_page()
    premium_page.select_days(TEST_PREMIUM_DAYS)
    premium_page.click_buy_premium()

    premium_page.fill_payment_form(
        TEST_CARD_NUMBER, TEST_CARD_ACTUAL, TEST_CARD_CVV, TEST_CARD_NAME
    )
    premium_page.click_pay()

    premium_page.submit_3ds(TEST_SECURE_CODE)
    premium_page.check_success_message()

    # Проверка, что премиум появился на странице тренера
    trainer_page.open_page()
    assert trainer_page.is_premium_active(), "Премиум не отображается после покупки"