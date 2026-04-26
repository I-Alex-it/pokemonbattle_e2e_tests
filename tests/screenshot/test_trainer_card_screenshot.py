import allure
from data.test_trainer_data import TEST_TRAINER_ID
from pages.trainer_page import TrainerPage
from locators.personal_page_locators import PersonalPageLocators


@allure.title("Скриншот карточки характеристик тренера")
@allure.tag("TrainerPage")
def test_trainer_card_screenshot(authorized_user, screenshot_test):
    driver = authorized_user
    trainer_page = TrainerPage(driver, TEST_TRAINER_ID)
    trainer_page.open_page()
    trainer_page.should_be_loaded()

    mask = [
        PersonalPageLocators.POKEBALLS,
        PersonalPageLocators.LVL,
        PersonalPageLocators.ACHIEVEMENTS,
        PersonalPageLocators.PREMIUM_ICON,
    ]

    screenshot_test(
        driver,
        element=PersonalPageLocators.TRAINER_CARD,
        mask=mask
    )