import allure
import pytest
from pages.premium_page import PremiumPage
from locators.premium_page_locators import PremiumPageLocators


@allure.title("Скриншот стоимости Премиума для разных диапазонов")
@allure.tag("PremiumPage")
@pytest.mark.parametrize("days", [
    29, 30, 179, 180, 364, 365
], ids=["29_days", "30_days", "179_days", "180_days", "364_days", "365_days"])
def test_premium_price_screenshot(authorized_user, screenshot_test, days):
    driver = authorized_user
    premium_page = PremiumPage(driver)

    premium_page.open_page()

    days_input = premium_page.check_clickable(PremiumPageLocators.days_input)
    days_input.clear()
    days_input.send_keys(str(days))

    premium_page.wait_discount_visible()

    # Делаем скриншот всей карточки премиума
    screenshot_test(
        driver,
        element=PremiumPageLocators.POKEMON_PREMIUM_CARD,
    )