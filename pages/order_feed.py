from .base_page import BasePage
from locators import LocatorOrder, LocatorMain
from selenium import webdriver
import allure

class OrderPage(BasePage):

    @allure.step("Инициализация класса")
    def __init__(self, driver: webdriver.Remote):
        super().__init__(driver)
    
    @allure.step("Создать заказ")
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
    
    @allure.step("Кликнуть на Оформить заказ")
    def click_order_button(self):
        self.click_element(LocatorOrder.BUTTON_ORDER)
        self.wait_for_element_visible(LocatorOrder.NUMBER_OF_ORDER)

    @allure.step("Получить количество сделанных заказов за все время")   
    def get_completed_for_all_time_text(self):
        return self.get_element_text(LocatorOrder.COUNTER_ALL_ORDER)
    
    @allure.step("Получить количесвто сделанных заказов за сегодня")
    def get_completed_for_today_text(self):
        return self.get_element_text(LocatorOrder.COUNTER_TODAY_ORDER)
    
    @allure.step("Получить номер заказа в разделе В работе")
    def get_done_orders_text(self):
        return self.get_element_text(LocatorOrder.IN_WORK)
    
    @allure.step("Получить номер заказа")
    def get_number_of_order_text(self):
        return '0'+(self.get_element_text(LocatorOrder.NUMBER_OF_ORDER))
    
    @allure.step("Кликнуть на конструткор")
    def click_constructor(self):
        self.click_element(LocatorMain.CONSTRUCTOR)

    @allure.step("Кликнуть на Ленту заказов")
    def click_orders_feed(self):
        self.click_element(LocatorMain.ORDER_FEED)
    
    @allure.step("Создать заказ и закрыть модальное окно")
    def create_and_close_modal(self):
        self.click_constructor()
        self.create_order('bun')
        self.create_order('sauce')
        self.create_order('filling')
        self.click_order_button()
        self.wait_for_element_invisible(LocatorOrder.ORDER_LOADER_IMG)
        self.wait_for_element_clickable(LocatorOrder.BUTTON_CLOSE_MODAL).click()
        self.wait_for_element_invisible(LocatorOrder.MODAL_OVERLAY)
        self.click_orders_feed()