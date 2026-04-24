import allure
from locators.pokemons_list_locators import PokemonsListLocators
from pages.base_page import BasePage


class PokemonsPage(BasePage):
    URL = "https://pokemonbattle.ru/"
    TITLE = 'Битва Покемонов'

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Проверяем, что страница покемонов загружена")
    def should_be_loaded(self):
        self.check_visible(PokemonsListLocators.trainer_card_id)

    @allure.step("Переход на страницу тренера")
    def go_to_trainer_page(self):
        trainers_button = self.check_clickable(PokemonsListLocators.trainers_button)
        trainers_button.click()
        self.wait.until(lambda d: d.current_url == "https://pokemonbattle.ru/trainers")

    @allure.step("Поиск покемона")
    def find_pokemons(self, pokemon_id: str):
        search_input = self.check_clickable(PokemonsListLocators.search_pokemon_input)
        search_input.click()
        search_input.send_keys(pokemon_id)
        return self.find_all_visible_elements(PokemonsListLocators.test_pokemon_card)