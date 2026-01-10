from pages.order_feed import OrderPage
from locators import LocatorOrder, LocatorMain
from selenium import webdriver
import time
import const
import allure

class TestOrder:
    def test_completed_for_all_time(self, authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_before = page.get_completed_for_all_time_text()
        page.click_constructor()
        page.create_order('bun')
        page.create_order('sauce')
        page.create_order('filling')
        page.click_order_button()
        time.sleep(2)
        page.click_element(LocatorOrder.BUTTON_CLOSE_MODAL)
        time.sleep(2)
        page.click_orders_feed()
        num_after = page.get_completed_for_all_time_text()
        assert int(num_after) > int(num_before)

    def test_completed_for_today(self, authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_before = page.get_completed_for_today_text()
        authorized_driver.get(const.BASE_URL)
        page.create_order('bun')
        page.create_order('sauce')
        page.create_order('filling')
        authorized_driver.find_element(LocatorOrder.BUTTON_ORDER).click()
        page.click_element(LocatorOrder.BUTTON_CLOSE_MODAL)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_after = page.get_completed_for_today_text()
        assert num_after > num_before
    
    def test_order_is_done(self, authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        list_order = page.get_done_orders_text()
        authorized_driver.get(const.BASE_URL)
        page.create_order('bun')
        page.create_order('sauce')
        page.create_order('filling')
        authorized_driver.find_element(LocatorOrder.BUTTON_ORDER).click()
        page.click_element(LocatorOrder.BUTTON_CLOSE_MODAL)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_of_order = page.get_number_of_order_text()
        assert num_of_order in list_order
        