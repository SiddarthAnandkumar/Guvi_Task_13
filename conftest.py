import pytest
from selenium import webdriver


@pytest.fixture()
def loading_url():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://jqueryui.com/droppable/")
    return driver
