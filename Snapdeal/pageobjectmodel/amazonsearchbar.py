import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utilties.commonutility import Utilities


class AmazonSearchBar(Utilities):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.search_locator = (By.CSS_SELECTOR, "#twotabsearchtextbox")
        self.product_name = "IPhone"
        self.products_name_locator = (By.XPATH, "//div[@class='left-pane-results-container']/div/div/div")
        self.product_locator_name ="iphone 16 pro 256+gb"


    def search_bar(self):
        self.driver.find_element(*self.search_locator).send_keys(self.product_name)
        time.sleep(2)
        wait = WebDriverWait(self.driver, 10)
        products_name = wait.until(expected_conditions.presence_of_all_elements_located(self.products_name_locator))
        print(len(products_name))

        for product in products_name:
            if product.get_attribute("aria-label") == self.product_locator_name:
                product.click()
                break

        time.sleep(3)

