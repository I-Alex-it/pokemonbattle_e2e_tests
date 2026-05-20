import os
import sys
import io
import pytest
import requests
from pathlib import Path
from PIL import Image, ImageChops
from selenium.webdriver import Chrome
from dotenv import load_dotenv
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from data.test_trainer_data import (
    TEST_CARD_NUMBER, TEST_CARD_NAME, TEST_CARD_ACTUAL,
    TEST_CARD_CVV, TEST_SECURE_CODE, TEST_PREMIUM_DAYS
)
from locators.login_page_locators import LoginPageLocators


# ========== ФИКСТУРЫ ==========

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="session", autouse=True)
def load_envs():
    load_dotenv()


@pytest.fixture
def authorized_user(driver):
    driver.get("https://pokemonbattle.ru/login")
    driver.find_element(*LoginPageLocators.login_input).send_keys(os.getenv('LOGIN'))
    driver.find_element(*LoginPageLocators.password_input).send_keys(os.getenv('PASSWORD'))
    driver.find_element(*LoginPageLocators.login_button).click()
    WebDriverWait(driver, 5).until(EC.url_to_be("https://pokemonbattle.ru/"))
    yield driver


@pytest.fixture
def clear_premium():
    token = os.getenv("TRAINER_TOKEN")
    if token:
        requests.post("https://lavka.pokemonbattle.ru/cancel_premium", headers={"trainer_token": token})
    yield
    if token:
        requests.post("https://lavka.pokemonbattle.ru/cancel_premium", headers={"trainer_token": token})


@pytest.fixture
def buy_premium_via_api():
    token = os.getenv("TRAINER_TOKEN")
    if not token:
        pytest.skip("TRAINER_TOKEN не задан в .env")

    url = "https://lavka.pokemonbattle.ru/payments"
    headers = {"trainer_token": token, "Content-Type": "application/json"}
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
    requests.post("https://lavka.pokemonbattle.ru/cancel_premium", headers={"trainer_token": token})


# ========== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ СКРИНШОТОВ ==========

def hide_element(driver, locator):
    if hasattr(locator, "get_attribute"):
        elems = [locator]
    elif isinstance(locator, tuple):
        elems = driver.find_elements(*locator)
    else:
        raise Exception("Некорректный элемент/локатор!")
    for el in elems:
        driver.execute_script(
            "arguments[0].style.transition='none';"
            "arguments[0].style.opacity='0';", el
        )


@pytest.fixture
def screenshot_test(snapshot, request):
    browser_name = "chrome"

    def run(
        driver,
        element=None,
        mask: list = None
    ):
        if mask:
            for loc in mask:
                try:
                    hide_element(driver, loc)
                except Exception:
                    pass

        if element is None:
            png = driver.get_screenshot_as_png()
        else:
            if isinstance(element, tuple):
                element = driver.find_element(*element)
            png = element.screenshot_as_png

        # Используем имя теста как имя снапшота
        snapshot_name = request.node.name + ".png"
        snapshot.assert_match(png, snapshot_name)

    return run