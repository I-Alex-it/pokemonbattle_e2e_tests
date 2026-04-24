from selenium.webdriver.common.by import By

class PersonalPageLocators:
    pokemon_premium = (By.XPATH, '//div[@data-qa="premium"]')
    achievement_beginning = (By.XPATH, '//div[contains(@class, "beginning-icon")]')
    # Элемент Premium на странице тренера (над id тренера)
    PREMIUM_LABEL = (By.XPATH, '//a[contains(@class, "header_card_trainer")]//div[contains(@class, "premium_text")]')