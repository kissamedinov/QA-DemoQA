import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_select_demoqa(driver):
    driver.get("https://demoqa.com/select-menu")

    select_element = driver.find_element(By.ID, "oldSelectMenu")
    select = Select(select_element)

    select.select_by_visible_text("Blue")
    select.select_by_value("4")

    selected_option = select.first_selected_option.text
    assert selected_option == "Purple"
