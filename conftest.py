from selenium import webdriver
from locators import AuthorizeUser
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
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
    email = 'kittycatty6@yandex.ru'
    password = '123456'
    name = 'Jane'
    payload = {"name": name, "email": email, "password": password}
    response = requests.post(const.BASE_URL + const.CREATE_USER_HANDLE, data=payload)
    token = response.json()['accessToken']
    driver.get(const.BASE_URL+const.LOGIN_URL)
    wait = WebDriverWait(driver, 5)
    wait.until(EC.presence_of_element_located(AuthorizeUser.FIELD_EMAIL))
    driver.find_element(*AuthorizeUser.FIELD_EMAIL).send_keys(email)
    driver.find_element(*AuthorizeUser.FIELD_PASSWORD).send_keys(password)
    login_page_url = driver.current_url
    driver.find_element(*AuthorizeUser.BUTTON_LOGIN).click()
    wait.until(EC.url_changes(login_page_url))
    yield driver
    requests.delete(const.BASE_URL+const.DELETE_USER_HANDLE, headers={'Authorization': token})


