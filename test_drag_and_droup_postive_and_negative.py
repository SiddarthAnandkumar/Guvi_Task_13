import time

import pytest
from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


def test_verify_drag_and_drop_works(loading_url):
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

def test_verify_success_message_is_displayed_after_drag_drop(loading_url):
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

def test_verify_able_to_drag_and_drop_using_click_and_hold(loading_url):
    driver=loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    action = ActionChains(driver)
    action.click_and_hold(drag).perform()
    action.move_to_element(drop).perform()
    action.release().perform()
    time.sleep(5)
    success_msg = driver.find_element(By.XPATH, "//p[text()='Dropped!']").is_displayed()
    assert success_msg == True, "The message was not displayed"
    driver.quit()

def test_Verify_drag_and_drop_still_works_after_refreshing_the_page(loading_url):
    driver=loading_url
    driver.refresh()
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    action = ActionChains(driver)
    action.click_and_hold(drag).perform()
    action.move_to_element(drop).perform()
    action.release().perform()
    time.sleep(5)
    success_msg = driver.find_element(By.XPATH, "//p[text()='Dropped!']").is_displayed()
    assert success_msg == True, "The message was not displayed"
    driver.quit()

def test_Verify_drag_and_drop_works_repeatedly_in_the_same_session(loading_url):
    driver = loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    action = ActionChains(driver)
    action.click_and_hold(drag).perform()
    action.move_to_element(drop).perform()
    action.release().perform()
    time.sleep(5)
    success_msg = driver.find_element(By.XPATH, "//p[text()='Dropped!']").is_displayed()
    assert success_msg == True, "The message was not displayed"
    driver.refresh()
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    action = ActionChains(driver)
    action.click_and_hold(drag).perform()
    action.move_to_element(drop).perform()
    action.release().perform()
    time.sleep(5)
    success_msg = driver.find_element(By.XPATH, "//p[text()='Dropped!']").is_displayed()
    assert success_msg == True, "The message was not displayed"
    driver.quit()

def test_Drag_and_Drop_Fails_Due_to_Incorrect_Source_Locator(loading_url):

    driver = loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    with pytest.raises(NoSuchElementException):
        drag = driver.find_element(By.XPATH, "//div[@class='ui-t-content ui-draggable ui-draggable-handle']")
        action = ActionChains(driver)
        action.click_and_hold(drag).perform()
    driver.quit()

def test_Drag_and_Drop_Fails_Due_to_Incorrect_Target_Locator(loading_url):
    driver = loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    action = ActionChains(driver)
    action.click_and_hold(drag).perform()
    with pytest.raises(NoSuchElementException):
        drop = driver.find_element(By.XPATH, "//div[@class='ui-header ui-droppable']")
        action.move_to_element(drop).perform()

    driver.quit()

def test_verify_Drag_and_Drop_Fails_When_Iframe_Is_Not_Switched(loading_url):
    driver=loading_url
    time.sleep(3)

    with pytest.raises(NoSuchElementException):
        drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
        drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
        action = ActionChains(driver)
        action.drag_and_drop(drag, drop).perform()

    driver.quit()

def test_verify_Droppable_Area_Text_Remains_Unchanged_When_Drag_Is_Not_Performed(loading_url):

    driver = loading_url
    time.sleep(3)
    driver.switch_to.frame(0)
    drag = driver.find_element(By.XPATH, "//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
    drop = driver.find_element(By.XPATH, "//div[@class='ui-widget-header ui-droppable']")
    text=driver.find_element(By.XPATH,"//p[text()='Drop here']").is_displayed()
    assert text==True, "The message was not displayed"
