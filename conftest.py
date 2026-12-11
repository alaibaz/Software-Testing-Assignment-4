"""Fresh browser session per test and failure screenshot attachment."""
import os
from pathlib import Path
import pytest
from selenium import webdriver

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


@pytest.fixture
def driver():
    browser_name = os.getenv("BROWSER", "chrome").lower()
    if browser_name == "edge":
        options = webdriver.EdgeOptions()
        if os.getenv("HEADLESS", "0") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        browser = webdriver.Edge(options=options)
    else:
        options = webdriver.ChromeOptions()
        if os.getenv("HEADLESS", "0") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.get("https://www.saucedemo.com/")
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            safe_name = item.name.replace("/", "_").replace("[", "_").replace("]", "")
            path = SCREENSHOT_DIR / f"{safe_name}.png"
            browser.save_screenshot(str(path))
            try:
                import pytest_html
                extras = getattr(report, "extras", [])
                extras.append(pytest_html.extras.image(str(path), name=path.name))
                report.extras = extras
            except (ImportError, AttributeError):
                pass
