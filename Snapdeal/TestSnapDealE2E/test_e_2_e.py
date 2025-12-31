import time

import pytest
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.expected_conditions import presence_of_element_located, presence_of_all_elements_located
from selenium.webdriver.support.wait import WebDriverWait

from pageobjectmodel.amazonaddtocard import AmazonAddToCart
from pageobjectmodel.amazondelitem import Amazondelitem
from pageobjectmodel.amazonfindproduct import AmazonFindProduct
from pageobjectmodel.amazonsearchbar import AmazonSearchBar
from pageobjectmodel.amazonsortby import AmazonSortBy
from pageobjectmodel.amazonurl import AmazonUrl

driver = None

class Test_SnapDeal_E2E:

    def test_Browser(self,multi_browser_setup):
        global driver
        driver = multi_browser_setup
        provide_url = AmazonUrl(driver)
        provide_url.url_amazon()


    def test_search(self):
       searchbar = AmazonSearchBar(driver)
       searchbar.search_bar()


    def test_sort(self):
        amazon_sort_by = AmazonSortBy(driver)
        amazon_sort_by.amazon_sort()


    def test_find_product(self):
        amazon_find_product = AmazonFindProduct(driver)
        amazon_find_product.find_product()


    def test_add_to_cart(self):
       amazon_add_to_cart = AmazonAddToCart(driver)
       amazon_add_to_cart.add_to_cart()
       time.sleep(5)


    def test_go_to_cart(self):
        amazon_go_cart = Amazondelitem(driver)
        amazon_go_cart.cartdelete()
        time.sleep(5)






