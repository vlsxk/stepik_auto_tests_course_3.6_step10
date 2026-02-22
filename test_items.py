import time

from selenium.webdriver.common.by import By

link = "https://www.google.com"


def test_guest_should_see_login_link(browser):
    browser.get(link)
    time.sleep(5)
    lalala=browser.find_element(By.CSS_SELECTOR, "body > div.L3eUgb > div.o3j99.ikrT4e.om7nvf > form > div:nth-child(1) > div.A8SBwf > div.FPdoLc.lJ9FBc > center > input.gNO89b")
    assert lalala.is_displayed(), "NOT DESPLAYED"