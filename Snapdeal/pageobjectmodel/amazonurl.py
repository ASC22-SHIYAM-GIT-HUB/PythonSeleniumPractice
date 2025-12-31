import time

from utilties.commonutility import Utilities


class AmazonUrl(Utilities):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.ur_link = "https://amazon.in/"


    def url_amazon(self):
        self.driver.get(self.ur_link)
        print(self.driver.title)
        time.sleep(1)