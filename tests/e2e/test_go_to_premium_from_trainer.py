from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.test_trainer_data import TEST_TRAINER_ID
from locators.personal_page_locators import PersonalPageLocators
from locators.pokemons_list_locators import PokemonsListLocators


def test_go_to_premium_from_trainer_page(authorized_user):
    driver = authorized_user
    wait = WebDriverWait(driver, 5)

    driver.get("https://pokemonbattle.ru/trainers")
    wait.until(EC.url_to_be("https://pokemonbattle.ru/trainers"))

    trainer_card_id = wait.until(
        EC.element_to_be_clickable(PokemonsListLocators.trainer_card_id)
    )
    trainer_card_id.click()

    wait.until(EC.url_to_be(f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"))
    assert driver.current_url == f"https://pokemonbattle.ru/trainer/{TEST_TRAINER_ID}"

    pokemon_premium = wait.until(
        EC.element_to_be_clickable(PersonalPageLocators.pokemon_premium)
    )
    pokemon_premium.click()

    wait.until(EC.url_to_be("https://pokemonbattle.ru/premium"))
    assert driver.current_url == "https://pokemonbattle.ru/premium"