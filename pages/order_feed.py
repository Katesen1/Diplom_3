from .base_page import BasePage
from locators import LocatorOrder, LocatorMain
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
import time

class OrderPage(BasePage):
    def __init__(self, driver: webdriver.Remote):
        super().__init__(driver)
    
    def create_order(self, ingredient_type):
        if ingredient_type == "bun":
            source_locator = LocatorMain.FIRST_BUN
        elif ingredient_type == "sauce":
            source_locator = LocatorMain.FIRST_SAUCE
        elif ingredient_type == "filling":
            source_locator = LocatorMain.FIRST_FILLING
        source_element = self.wait_for_element_visible(source_locator)
        self.scroll_to_element(source_element)
        target_element = self.wait_for_element_visible(LocatorMain.CONSTRUCTOR_AREA)
        self.drag_and_drop(source_element, target_element)
        time.sleep(2)
    
    def click_order_button(self):
        self.click_element(LocatorOrder.BUTTON_ORDER)
        self.wait_for_element_visible(LocatorOrder.NUMBER_OF_ORDER)
        
    def get_completed_for_all_time_text(self):
        return self.get_element_text(LocatorOrder.COUNTER_ALL_ORDER)
    
    def get_completed_for_today_text(self):
        return self.get_element_text(LocatorOrder.COUNTER_TODAY_ORDER)
    
    def get_done_orders_text(self):
        return self.get_element_text(LocatorOrder.IN_WORK)
    
    def get_number_of_order_text(self):
        return '0'+(self.get_element_text(LocatorOrder.NUMBER_OF_ORDER))
    
    def click_constructor(self):
        self.click_element(LocatorMain.CONSTRUCTOR)

    def click_orders_feed(self):
        self.click_element(LocatorMain.ORDER_FEED)
    
    def create_and_close_modal(self):
        self.click_constructor()
        self.create_order('bun')
        self.create_order('sauce')
        self.create_order('filling')
        self.click_order_button()
        self.wait.until(EC.invisibility_of_element_located(LocatorOrder.ORDER_LOADER_IMG))
        self.wait_for_element_clickable(LocatorOrder.BUTTON_CLOSE_MODAL).click()
        self.wait.until(EC.invisibility_of_element_located(LocatorOrder.MODAL_OVERLAY))
        self.click_orders_feed()