from selenium.webdriver.common.by import By
from data.test_trainer_data import TEST_TRAINER_ID, TEST_TRAINER_POKEMON_ID


class PokemonsListLocators:
    trainer_card_id = (By.XPATH, f"//div[@class='header_card_trainer_id_num' and text()='{TEST_TRAINER_ID}']")
    search_pokemon_input = (By.ID,"filter_type_search_1")
    test_pokemon_card = (By.XPATH, f"//div[@data-id='{TEST_TRAINER_POKEMON_ID}']")
    trainers_button = (By.XPATH, '//a[contains(@href, "/")]//div[contains(text(), "Тренеры")]')