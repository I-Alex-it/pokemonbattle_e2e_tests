from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data.test_trainer_data import TEST_TRAINER_ID
from locators.premium_page_locators import PremiumPageLocators


def test_cancel_premium(authorized_user, buy_premium_via_api):
    driver = authorized_user
    wait = WebDriverWait(driver, 10)

    # Переход на страницу тренера (где есть кнопка премиума)
    driver.get(f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}")
    wait.until(EC.url_to_be(f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"))

    # Нажимаем на иконку премиума
    premium_icon = wait.until(EC.element_to_be_clickable(PremiumPageLocators.open_premium_settings))
    premium_icon.click()

    # Отмена подписки
    cancel_btn = wait.until(EC.element_to_be_clickable(PremiumPageLocators.cancel_premium_first))
    cancel_btn.click()

    confirm_btn = wait.until(EC.element_to_be_clickable(PremiumPageLocators.cancel_premium_confirm))
    confirm_btn.click()

    # Проверка сообщения об отмене
    cancel_msg = wait.until(EC.visibility_of_element_located(PremiumPageLocators.cancel_success_message))
    assert cancel_msg.text == "Вы отменили подписку :("