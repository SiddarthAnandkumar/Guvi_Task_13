import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


def test_drag_and_drop(loading_url):
    driver=loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    action = ActionChains(driver)
    action.drag_and_drop(drag, drop).perform()
    time.sleep(5)
    success_msg = driver.find_element(By.XPATH, "//p[text()='Dropped!']").is_displayed()
    assert success_msg == True, "The message was not displayed"
    driver.quit()
