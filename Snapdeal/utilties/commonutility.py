class Utilities:
    def __init__(self,driver):
        self.driver = driver

    def gettitle_url(self):
        title_url = self.driver.title
        return title_url


    def gettitle_searchbar(self):
        title_link_searchbar= self.driver.current_url
        return title_link_searchbar
