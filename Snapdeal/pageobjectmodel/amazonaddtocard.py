import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utilties.commonutility import Utilities


class AmazonAddToCart(Utilities):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.windows = driver.window_handles
        self.add_to_cart_path = (By.ID, "add-to-cart-button")
        self.add_to_cart_text_path = (By.CSS_SELECTOR,"#NATC_SMART_WAGON_CONF_MSG_SUCCESS h1")

    def add_to_cart(self,num=1):
        self.driver.switch_to.window(self.windows[1])
        add_to_cart_btn = WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.add_to_cart_path))
        add_to_cart_btn.click()
        add_to_cart_btn_text = WebDriverWait(self.driver, 15).until(expected_conditions.presence_of_element_located(self.add_to_cart_text_path))
        print(add_to_cart_btn_text.text)
        assert "Added to cart" in add_to_cart_btn_text.text , "This element doesn't exist"
        time.sleep(1)