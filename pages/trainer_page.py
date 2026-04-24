import allure
from locators.personal_page_locators import PersonalPageLocators
from pages.base_page import BasePage


class TrainerPage(BasePage):
    URL_TEMPLATE = "https://pokemonbattle.ru/trainer/{}"

    def __init__(self, driver, trainer_id):
        super().__init__(driver)
        self.trainer_id = trainer_id

    @allure.step("Открываем страницу тренера")
    def open_page(self):
        self.open(self.URL_TEMPLATE.format(self.trainer_id))

    @allure.step("Проверяем, что страница тренера загружена")
    def should_be_loaded(self):
        self.check_visible(PersonalPageLocators.pokemon_premium)

    @allure.step("Переход в раздел покупки премиума")
    def go_to_premium(self):
        premium_button = self.check_clickable(PersonalPageLocators.pokemon_premium)
        premium_button.click()
        self.wait.until(lambda d: d.current_url == "https://pokemonbattle.ru/premium")

    @allure.step("Проверка активности ачивки")
    def check_achievement_active(self):
        achievement = self.check_visible(PersonalPageLocators.achievement_beginning)
        classes = achievement.get_attribute("class")
        assert "active" in classes, f"Ачивка не активна. Классы: {classes}"