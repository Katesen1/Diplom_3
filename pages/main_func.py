from .base_page import BasePage
from locators import LocatorMain
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
import allure

class MainPage(BasePage):

    @allure.step("Инициализация класса")
    def __init__(self, driver: webdriver.Remote):
        super().__init__(driver)

    @allure.step("Кликнуть на Конструктор")
    def click_constructor(self):
        self.click_element(LocatorMain.CONSTRUCTOR)

    @allure.step("Кликнуть на Ленту заказов")
    def click_orders_feed(self):
        self.click_element(LocatorMain.ORDER_FEED)
    
    @allure.step("Кликнуть на ингедиент")
    def click_ingredient(self, ingredient_type):
        if ingredient_type == "bun":
            self.click_with_scroll(LocatorMain.FIRST_BUN)
        elif ingredient_type == "sauce":
            self.click_with_scroll(LocatorMain.FIRST_SAUCE)
        elif ingredient_type == 'filling':
            self.click_with_scroll(LocatorMain.FIRST_FILLING)
    
    @allure.step("Получить название булочки")
    def get_bun_text(self):
        return self.get_element_text(LocatorMain.FIRST_BUN)
    
    @allure.step("Получить название соуса")
    def get_sauce_text(self):
        return self.get_element_text(LocatorMain.FIRST_SAUCE)

    @allure.step("Получить название начинки")
    def get_filling_text(self):
        return self.get_element_text(LocatorMain.FIRST_FILLING)

    @allure.step("Получить текст из модального окна")
    def get_text_modal(self):
        self.wait_for_element_visible(LocatorMain.INGREDIENT_MODAL_OPEN)
        return self.get_element_text(LocatorMain.INGREDIENT_MODAL_OPEN)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.wait_for_element_visible(LocatorMain.INGREDIENT_MODAL_CLOSE)
        self.click_element(LocatorMain.INGREDIENT_MODAL_CLOSE)
        self.wait.until(EC.invisibility_of_element_located(LocatorMain.INGREDIENT_MODAL))
    
    @allure.step("Получить количество ингредиента")
    def get_ingredient_counter(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        counters = ingredient.find_elements(*LocatorMain.COUNTER)

        if counters:
            text = counters[0].text.strip()
            return int(text) if text else 0
        else:
            return 0

    @allure.step("Добавить ингредиент в конструктор бургера")
    def add_ingredient_to_constructor(self, ingredient_type):
        if ingredient_type == "bun":
            source_locator = LocatorMain.FIRST_BUN
        elif ingredient_type == "sauce":
            source_locator = LocatorMain.FIRST_SAUCE
        elif ingredient_type == "filling":
            source_locator = LocatorMain.FIRST_FILLING
        source_element = self.wait_for_element_visible(source_locator)
        target_element = self.wait_for_element_visible(LocatorMain.CONSTRUCTOR_AREA)
        initial_counter = self.get_ingredient_counter(source_locator)
        self.drag_and_drop(source_element, target_element)
        self.wait_for_element_visible(LocatorMain.FIRST_BUN_IS_CHOSEN)
        new_counter = self.get_ingredient_counter(source_locator)
        return initial_counter, new_counter