import allure
import pytest
from pages.pokemons_page import PokemonsPage

@pytest.mark.ui
@allure.title("Переход на страницу тренера с главной")
@allure.tag("Navigation")
def test_go_to_trainer_page(authorized_user):
    driver = authorized_user
    pokemons_page = PokemonsPage(driver)

    pokemons_page.open_page()
    assert driver.current_url == pokemons_page.URL

    pokemons_page.go_to_trainer_page()
    assert driver.current_url == "https://pokemonbattle.ru/trainers"