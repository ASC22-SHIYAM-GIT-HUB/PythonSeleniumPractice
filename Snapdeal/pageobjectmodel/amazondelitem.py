import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from TestSnapDealE2E.conftest import driver
from utilties.commonutility import Utilities


class Amazondelitem(Utilities):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.cart_path = (By.XPATH, "//a[contains(@href, '?ref_=sw_gtc')]")
        self.del_button = (By.CSS_SELECTOR, "input[value='Delete']")
        self.text_path = (By.CSS_SELECTOR, ".a-size-medium.sc-number-of-items")
        self.text_active_path = (By.XPATH,"//a[contains(@href,'ox_sc_act_title_delete_1')]")

    def cartdelete(self):
        self.driver.find_element(*self.cart_path).click()
        time.sleep(5)
        wait = WebDriverWait(self.driver, 10)
        deletes = wait.until(
        expected_conditions.presence_of_all_elements_located(self.del_button))
        deletes[0].click()
        text_to_verify =WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.text_path))
        print(repr(text_to_verify.text))
        assert "0 items" in text_to_verify.text , "Have to check"
        data = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH,"//span[contains(@id,'sc-list-item-removed-msg-text-delete')]")))
        print(data.text)
        assert data.text == "Apple iPhone 17 Pro (256GB) - Deep Blue with Protect+ with Apple... was removed from Shopping Cart."
        print(data.text.replace("...",""))
        text_active = WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_element_located(self.text_active_path))
        print(repr(text_active.text))
        time.sleep(5)

