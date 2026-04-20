from locators.pokemons_list_locators import PokemonsListLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_go_to_trainer_page(authorized_user):
    driver = authorized_user
    wait = WebDriverWait(driver, 5)

    driver.get("https://pokemonbattle.ru/")
    assert driver.current_url == "https://pokemonbattle.ru/"

    trainers_button = wait.until(
        EC.element_to_be_clickable(PokemonsListLocators.trainers_button)
    )
    trainers_button.click()

    wait.until(EC.url_to_be("https://pokemonbattle.ru/trainers"))
    assert driver.current_url == "https://pokemonbattle.ru/trainers"