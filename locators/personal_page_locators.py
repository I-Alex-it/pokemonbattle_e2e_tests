from selenium.webdriver.common.by import By

class PersonalPageLocators:
    pokemon_premium = (By.XPATH, '//div[@data-qa="premium"]')
    achievement_beginning = (By.XPATH, '//div[contains(@class, "beginning-icon")]')
