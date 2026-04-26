import allure
from data.test_trainer_data import TEST_TRAINER_ID
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage


@allure.title("Отмена Премиума")
@allure.tag("Premium")
def test_cancel_premium(authorized_user, buy_premium_via_api):
    driver = authorized_user
    premium_page = PremiumPage(driver)
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)

    premium_page.open_page()
    premium_page.cancel_subscription()
    premium_page.check_cancel_message()

    trainer_page.open_page()
    assert not trainer_page.is_premium_active(), "Премиум всё ещё отображается после отмены"