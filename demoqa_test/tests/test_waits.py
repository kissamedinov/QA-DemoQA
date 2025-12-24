import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


@pytest.fixture
def driver():
    driver = webdriver.Chrome()

    
    driver.implicitly_wait(10)

    driver.maximize_window()
    yield driver
    driver.quit()


def test_waits_demoqa(driver):
    driver.get("https://demoqa.com/dynamic-properties")

    
    wait = WebDriverWait(driver, 10)
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_button.click()

    fluent_wait = WebDriverWait(
        driver,
        timeout=15,
        poll_frequency=1,
        ignored_exceptions=[NoSuchElementException]
    )

    visible_button = fluent_wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    assert visible_button.is_displayed()
