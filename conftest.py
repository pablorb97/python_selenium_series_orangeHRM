import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BaseUrl = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
Username = "Admin"
Password = "admin123"


@pytest.fixture(scope="class", autouse=True)
def browser_setup(request):
    chrome_options = Options()
    # Remove the next line for parallel runs
    #chrome_options.add_experimental_option("detach", True)

    service = Service(ChromeDriverManager().install())
    request.cls.driver = webdriver.Chrome( service=service, options = chrome_options)

    yield

    request.cls.driver.quit()

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    today = datetime.date.today()
    report_dir = Path("hrmreports", today.strftime("%Y%m%d"))
    report_dir.mkdir(parents=True, exist_ok=True)
    pytest_html = report_dir / f"Report_{datetime.datetime.now().strftime('%Y%m%d%H%M')}.html"
    config.option.htmlpath = str(pytest_html)
    config.option.self_contained_html = True

def pytest_html_report_title(report):
    report.title = "OrangeHRM Test Report"