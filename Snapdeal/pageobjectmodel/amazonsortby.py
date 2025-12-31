import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageobjectmodel.amazonurl import AmazonUrl
from utilties.commonutility import Utilities


class AmazonSortBy(Utilities):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.sort_by_path = (By.XPATH, "//span/span/span[text()='Featured']")
        self.sort_by_options_path = (By.XPATH, "//div[@class='a-popover-inner']/ul/li/a")
        self.option_to_lookout = "Price: Low to High"

    def amazon_sort(self):
        wait = WebDriverWait(self.driver, 10)
        sort_by = wait.until(expected_conditions.presence_of_element_located(self.sort_by_path))
        sort_by.click()
        time.sleep(2)
        wait = WebDriverWait(self.driver, 10)
        sort_by_options = wait.until(expected_conditions.presence_of_all_elements_located(self.sort_by_options_path))
        print(len(sort_by_options))

        for option in sort_by_options:
            if option.text == self.option_to_lookout:
                option.click()
                break
        time.sleep(2)