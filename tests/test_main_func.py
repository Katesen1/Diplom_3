from pages.main_func import MainPage
from locators import LocatorMain
from selenium import webdriver
import const
import pytest
import allure

class TestMain:
    @allure.title("Проверка перехода по клику на Коструктор")
    def test_click_constructor(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL+const.FEED_URL)
        page.click_constructor()
        assert driver.current_url == const.BASE_URL
    
    @allure.title("Проверка перехода по клику на Ленту заказов")
    def test_click_orders_feed(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        page.click_orders_feed()
        assert driver.current_url == const.BASE_URL+const.FEED_URL

    @allure.title("Проверка появления всплывающего окна при клике на булку")
    def test_click_bun(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        text1 = page.get_bun_text()
        page.click_ingredient('bun')
        text2 = page.get_text_modal()
        page.close_modal()
        assert text1 in text2

    @allure.title("Проверка появления всплывающего окна при клике на соус")
    def test_click_sauce(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        text1 = page.get_sauce_text()
        page.click_ingredient('sauce')
        text2 = page.get_text_modal()
        page.close_modal()
        assert text1 in text2
    
    @allure.title("Проверка появления всплывающего окна при клике на начинку")
    def test_click_filling(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        text1 = page.get_filling_text()
        page.click_ingredient('filling')
        text2 = page.get_text_modal()
        page.close_modal()
        assert text1 in text2
    
    @allure.title("Проверка закрытия всплывающего окна при клике на крестик")
    def test_close_ingredient_modal(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        page.click_ingredient('filling')
        page.close_modal()
        modal = page.find_element(LocatorMain.INGREDIENT_MODAL)
        assert not modal.is_displayed()
    
    @allure.title("Проверка изменения счетчика при добавлении ингредиента в заказ")
    def test_count_ingredient(self, driver: webdriver.Remote):
        page = MainPage(driver)
        driver.get(const.BASE_URL)
        initial_count = page.get_ingredient_counter(LocatorMain.FIRST_BUN_FOR_COUNT)
        page.add_ingredient_to_constructor('bun')
        final_count = page.get_ingredient_counter(LocatorMain.FIRST_BUN_FOR_COUNT)
        assert final_count > initial_count

    