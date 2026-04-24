import pytest
import requests
from selenium.webdriver import Chrome
from dotenv import load_dotenv
import os
from data.test_trainer_data import (
    TEST_CARD_NUMBER, TEST_CARD_NAME, TEST_CARD_ACTUAL,
    TEST_CARD_CVV, TEST_SECURE_CODE, TEST_PREMIUM_DAYS
)
from locators.login_page_locators import LoginPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    """Создаёт драйвер Chrome для каждого теста"""
    driver = Chrome()
    yield driver
    driver.quit()

@pytest.fixture(scope="session", autouse=True)
def load_envs():
    load_dotenv()

@pytest.fixture
def authorized_user(driver):

    driver.get("https://pokemonbattle.ru/login")

    login_input = driver.find_element(*LoginPageLocators.login_input)
    login_input.send_keys(os.getenv('LOGIN'))

    password_input = driver.find_element(*LoginPageLocators.password_input)
    password_input.send_keys(os.getenv('PASSWORD'))

    login_button = driver.find_element(*LoginPageLocators.login_button)
    login_button.click()

    WebDriverWait(driver, 5).until(
        EC.url_to_be("https://pokemonbattle.ru/")
    )

    yield driver


@pytest.fixture
def clear_premium():
    """Отменяет премиум (используется перед тестом покупки)"""
    token = os.getenv("TRAINER_TOKEN")
    if token:
        requests.post(
            "https://lavka.pokemonbattle.ru/cancel_premium",
            headers={"trainer_token": token}
        )
    yield
    requests.post(
        "https://lavka.pokemonbattle.ru/cancel_premium",
        headers={"trainer_token": token}
    )

@pytest.fixture
def buy_premium_vip_api():
    """Покупает премиум через API (перед тестом отмены)"""
    token = os.getenv("TRAINER_TOKEN")
    if not token:
        pytest.skip("TRAINER_TOKEN не задан в .env")

    url = "https://lavka.pokemonbattle.ru/payments"
    headers = {
        "trainer_token": token,
        "Content-Type": "application/json"
    }
    payload = {
        "order_type": "premium",
        "details": {
            "days": TEST_PREMIUM_DAYS,
            "card_number": TEST_CARD_NUMBER,
            "card_name": TEST_CARD_NAME,
            "card_actual": TEST_CARD_ACTUAL,
            "card_cvv": TEST_CARD_CVV,
            "secure_code": TEST_SECURE_CODE
        }
    }

    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200, f"Ошибка покупки премиума: {response.text}"
    yield
    # Очистка после теста (на случай, если тест отмены не сработал)
    requests.post(
        "https://lavka.pokemonbattle.ru/cancel_premium",
        headers={"trainer_token": token}
    )