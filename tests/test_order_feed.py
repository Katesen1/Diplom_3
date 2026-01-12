from pages.order_feed import OrderPage
from locators import LocatorOrder
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
import const
import time
import allure

class TestOrder:

    @allure.title("Проверка увеличения счетчика Выполнено за все время")
    def test_completed_for_all_time(self, authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_before = page.get_completed_for_all_time_text()
        page.create_and_close_modal()
        num_after = page.get_completed_for_all_time_text()
        assert int(num_after) > int(num_before)

    @allure.title("Проверка увеличения счетчика Выполнено за сегодня")
    def test_completed_for_today(self, authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL+const.FEED_URL)
        num_before = page.get_completed_for_today_text()
        page.create_and_close_modal()
        num_after = page.get_completed_for_today_text()
        assert int(num_after) > int(num_before)
    
    @allure.title("Проверка появления номера заказа в разделе В работе")
    def test_order_in_work(self,authorized_driver: webdriver.Remote):
        page = OrderPage(authorized_driver)
        authorized_driver.get(const.BASE_URL)
        page.create_order('bun')
        page.create_order('sauce')
        page.create_order('filling')
        page.click_order_button()
        page.wait.until(EC.invisibility_of_element_located(LocatorOrder.ORDER_LOADER_IMG))
        num_of_order = page.get_number_of_order_text()
        page.wait_for_element_clickable(LocatorOrder.BUTTON_CLOSE_MODAL).click()
        page.wait.until(EC.invisibility_of_element_located(LocatorOrder.MODAL_OVERLAY))
        page.click_orders_feed()
        page.wait.until(EC.invisibility_of_element_located(LocatorOrder.TEXT_IN_WORK))
        time.sleep(2)
        list = page.get_done_orders_text()
        assert num_of_order in list
        