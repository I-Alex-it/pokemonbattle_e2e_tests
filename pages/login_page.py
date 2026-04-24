import os
import allure
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://pokemonbattle.ru/login"
    TITLE = 'Битва Покемонов'
    BASE_URL = "https://pokemonbattle.ru/"

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открываем страницу авторизации")
    def open_page(self):
        self.open(self.URL)

    @allure.step("Выполняем вход")
    def login(self, user: str = None, pwd: str = None):
        self.driver.find_element(*LoginPageLocators.login_input).send_keys(user or os.getenv('LOGIN'))
        self.driver.find_element(*LoginPageLocators.password_input).send_keys(pwd or os.getenv('PASSWORD'))
        self.driver.find_element(*LoginPageLocators.login_button).click()