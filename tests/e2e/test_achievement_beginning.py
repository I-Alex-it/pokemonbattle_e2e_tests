import allure
import pytest
from data.test_trainer_data import TEST_TRAINER_ID
from pages.trainer_page import TrainerPage

@pytest.mark.ui
@allure.title("Проверка активности ачивки «Начало большого пути»")
@allure.tag("Achievements")
def test_achievement_beginning(authorized_user):
    driver = authorized_user
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)

    trainer_page.open_page()
    trainer_page.should_be_loaded()
    trainer_page.check_achievement_active()