from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.test_trainer_data import TEST_TRAINER_ID
from locators.personal_page_locators import PersonalPageLocators


def test_achievement_beginning_active(authorized_user):
    driver = authorized_user
    wait = WebDriverWait(driver, 5)

    driver.get(f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}")

    # Проверяем, что мы на правильной странице
    wait.until(EC.url_to_be(f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"))
    assert driver.current_url == f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"

    # Находим ачивку и проверяем активность
    achievement = wait.until(
        EC.visibility_of_element_located(PersonalPageLocators.achievement_beginning)
    )

    classes = achievement.get_attribute("class")
    assert "active" in classes, f"Ачивка не активна. Классы: {classes}"