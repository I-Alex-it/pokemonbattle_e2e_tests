import allure
from data.test_trainer_data import TEST_TRAINER_ID
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage


@allure.title("Отмена Премиума")
@allure.tag("Premium")
def test_cancel_premium(authorized_user, buy_premium_via_api):
    driver = authorized_user
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)
    premium_page = PremiumPage(driver)

    trainer_page.open_page()
    trainer_page.should_be_loaded()

    premium_page.open_premium_settings()
    premium_page.cancel_subscription()
    premium_page.check_cancel_message()