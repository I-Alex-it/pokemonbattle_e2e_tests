from selenium.webdriver.common.by import By

class PersonalPageLocators:
    pokemon_premium = (By.XPATH, '//div[@data-qa="premium"]')
    achievement_beginning = (By.XPATH, '//div[contains(@class, "beginning-icon")]')
    # Элемент Premium на странице тренера (над id тренера)
    PREMIUM_LABEL = (By.XPATH, '//a[contains(@class, "header_card_trainer")]//div[contains(@class, "premium_text")]')

    # Карточка тренера (весь блок с ID, городом и т.д.)
    TRAINER_CARD = (By.XPATH, '//div[contains(@class, "single_page_body_content_inner_top")]')

    # Динамические элементы (нужно скрыть при скриншоте)
    POKEBALLS = (By.XPATH, '//span[contains(text(), "Покеболы")]/ancestor::div[contains(@class, "single_page_body_content_inner_top_list_attr_one")]')
    LVL = (By.XPATH, '//span[contains(text(), "Уровень")]/ancestor::div[contains(@class, "single_page_body_content_inner_top_list_attr_one")]')
    ACHIEVEMENTS = (By.XPATH, '//div[contains(@class, "achievements_icon")]')
    PREMIUM_ICON = (By.XPATH, '//div[@data-qa="premium"]')