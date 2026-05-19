import allure
import pytest
from data.test_trainer_data import TEST_TRAINER_ID
from pages.trainer_page import TrainerPage

@pytest.mark.ui
@allure.title("Переход со страницы тренера в раздел покупки Премиума")
@allure.tag("Navigation")
def test_go_to_premium_from_trainer(authorized_user):
    driver = authorized_user
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)

    trainer_page.open_page()
    trainer_page.should_be_loaded()

    trainer_page.go_to_premium()
    assert driver.current_url == "https://pokemonbattle.ru/premium"