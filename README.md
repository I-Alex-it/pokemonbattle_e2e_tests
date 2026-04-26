# Pokemon Battle E2E Tests

E2E-тесты для сайта "Битва покемонов" с использованием Selenium и Page Object Model.

## Структура проекта
```
pokemonbattle_e2e_tests/
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── conftest.py
├── data/
│   └── test_trainer_data.py
├── locators/
│   ├── login_page_locators.py
│   ├── personal_page_locators.py
│   ├── pokemons_list_locators.py
│   └── premium_page_locators.py
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── pokemons_page.py
│   ├── premium_page.py
│   └── trainer_page.py
└── tests/
    ├── e2e/
    │   ├── test_achievement_beginning.py
    │   ├── test_buy_premium.py
    │   ├── test_cancel_premium.py
    │   ├── test_go_to_premium_from_trainer.py
    │   └── test_go_to_trainer_page.py
    └── screenshot/
        ├── test_payment_form_screenshot.py
        ├── test_premium_price_screenshot.py
        └── test_trainer_card_screenshot.py
```

## Запуск тестов

```bash
pytest tests/e2e/ -v
```
## Запуск с Allure
```
pytest tests/e2e/ --alluredir=allure-results
allure generate allure-results -o allure-report --clean --single-file