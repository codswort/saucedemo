import allure
import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "edge"]
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False
    )

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    with allure.step("Инициализация драйвера"):
        if browser == "chrome":
            options = webdriver.ChromeOptions()
            if headless:
                options.add_argument("--headless")

        # отключается менеджер паролей Chrome
            chrome_prefs = {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
            }

            options.add_experimental_option("prefs", chrome_prefs)

        # настройки браузера
            options.add_argument("--incognito")
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--disable-infobars")

            driver = webdriver.Chrome(options=options)


        elif browser == "edge":
            options = webdriver.EdgeOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Edge(options=options)

        else:
            raise ValueError("Unknown browser", browser)

    driver.implicitly_wait(10)
    yield driver
    with allure.step("Закрытие браузера"):
        driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot on fail",
                attachment_type=allure.attachment_type.PNG
            )