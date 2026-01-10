from selenium import webdriver
from pages.order_feed import OrderPage
from locators import AuthorizeUser
import pytest
import const
import requests

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()   
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def authorized_driver(driver: webdriver.Remote):
    payload = {"name": 'Evgenia', "email": 'belova15@yandex.ru', "password": '123456'}
    requests.post(const.BASE_URL + const.CREATE_USER_HANDLE, data=payload)
    # получить токен
    driver.find_element(AuthorizeUser.BUTTON_LOGIN_TO_ACCOUNT).click()
    driver.find_element(AuthorizeUser.FIELD_EMAIL).send_keys('belova15@yandex.ru')
    driver.find_element(AuthorizeUser.FIELD_PASSWORD).send_keys('123456')
    driver.find_element(AuthorizeUser.BUTTON_LOGIN).click()
    yield driver
    # удалить с токеном

@pytest.fixture
def create_order(driver: webdriver.Remote):
    driver.get(const.BASE_URL)
    page = OrderPage(driver)
    page.create_order('bun')
    page.create_order('sauce')
    page.create_order('filling')
    yield create_order