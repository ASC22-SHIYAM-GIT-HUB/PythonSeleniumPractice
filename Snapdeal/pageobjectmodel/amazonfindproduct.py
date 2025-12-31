import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utilties.commonutility import Utilities


class AmazonFindProduct(Utilities):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.products_path = (By.XPATH, "//div[@role='listitem']/div/div/span/div/div/div/div[2]/div/div/div/a")
        self.product_text = "iPhone 17 Pro (256GB) - Deep Blue with Protect+ with AppleCare Services"

    def find_product(self):
        wait = WebDriverWait(self.driver, 10)
        products = wait.until(expected_conditions.presence_of_all_elements_located(self.products_path))
        print(len(products))
        for product in products:
            wait = WebDriverWait(self.driver, 10)
            product_to_click = product.find_element(By.XPATH, ".//h2")
            if product_to_click.text == self.product_text:
                time.sleep(1)
                product_to_click.click()
                time.sleep(1)
                break
        time.sleep(2)