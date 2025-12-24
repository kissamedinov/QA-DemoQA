import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_actions_demoqa(driver):
    driver.get("https://demoqa.com/buttons")

    wait = WebDriverWait(driver, 10)
    actions = ActionChains(driver)

    
    double_click_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "doubleClickBtn"))
    )
    right_click_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "rightClickBtn"))
    )

    
    driver.execute_script("arguments[0].scrollIntoView(true);", double_click_btn)

    actions.double_click(double_click_btn).perform()
    actions.context_click(right_click_btn).perform()

    double_msg = wait.until(
        EC.visibility_of_element_located((By.ID, "doubleClickMessage"))
    )
    right_msg = wait.until(
        EC.visibility_of_element_located((By.ID, "rightClickMessage"))
    )

    assert double_msg.is_displayed()
    assert right_msg.is_displayed()
