from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
import allure

class BasePage:
    def __init__(self, driver: webdriver.Remote):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Ожидание видимости элемента {locator}")
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    @allure.step("Ожидание кликабельности элемента {locator}")
    def wait_for_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    @allure.step("Ожидание появления элемента")
    def wait_presence_of_element_located(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Ожидание исчезновения элемента")
    def wait_for_element_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Найти элемент")
    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    @allure.step("Ожидание смены урлов")
    def wait_until_url_changes(self, url):
        return self.wait.until(EC.url_changes(url))
    
    @allure.step("Получить текущий урл")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Скролл к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    
    @allure.step("Клик на элемент")
    def click_element(self, element_or_locator):
        if isinstance(element_or_locator, tuple):
            element = self.wait_for_element_clickable(element_or_locator)
            element.click() 
        else:
            element_or_locator.click()
    
    @allure.step("Клик на элемент с ожиданием и скроллом")
    def click_with_scroll(self, locator):
        element = self.wait_for_element_visible(locator)
        self.scroll_to_element(element)
        element = self.wait_for_element_clickable(locator)
        self.click_element(element)
    
    @allure.step("Получить текст элемента")
    def get_element_text(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text
    
    @allure.step("Перетаскивание объекта")
    def drag_and_drop(self, source_element, target_element):
        # Для firefox не работает ни один из способов ниже
        # actions.drag_and_drop(source_element, target_element).perform()
        # actions.click_and_hold(source_element)\
        #    .move_to_element(target_element)\
        #    .move_by_offset(1, 0)\
        #    .release(target_element)\
        #    .perform()
        js = """
        var source = arguments[0];
        var target = arguments[1];
        var dragStartEvent = new DragEvent('dragstart', {
            bubbles: true,
            dataTransfer: new DataTransfer()
        });
        source.dispatchEvent(dragStartEvent);

        var dragOverEvent = new DragEvent('dragover', { bubbles: true });
        target.dispatchEvent(dragOverEvent);

        var dropEvent = new DragEvent('drop', {
            bubbles: true,
            dataTransfer: dragStartEvent.dataTransfer
        });
        target.dispatchEvent(dropEvent);
        """
        self.driver.execute_script(js, source_element, target_element)

  