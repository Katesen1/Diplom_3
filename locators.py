from selenium.webdriver.common.by import By

class LocatorMain:
    CONSTRUCTOR = (By.XPATH, ".//a[@href='/' and contains(@class, 'AppHeader_header__link')]")  
    ORDER_FEED = (By.XPATH, ".//a[@href='/feed']")
    FIRST_BUN = (By.XPATH, ".//p[contains(text(), 'Флюоресцентная булка')]")
    FIRST_BUN_FOR_COUNT = (By.XPATH, ".//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']")
    FIRST_BUN_IS_CHOSEN = (By.XPATH, ".//span[contains(text(), 'Флюоресцентная булка')]")
    FIRST_SAUCE = (By.XPATH, ".//p[contains(text(), 'Соус Spicy')]")
    FIRST_FILLING = (By.XPATH, ".//p[contains(text(), 'Мясо')]")
    INGREDIENT_MODAL_OPEN = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]")
    INGREDIENT_MODAL = (By.XPATH, ".//section[contains(@class, 'Modal_modal')]")
    INGREDIENT_MODAL_CLOSE = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")
    COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]")
    CONSTRUCTOR_AREA = (By.XPATH, ".//section[contains(@class, 'BurgerConstructor')]")


class LocatorOrder:
    COUNTER_ALL_ORDER = (By.XPATH, "//p[contains(@class, 'OrderFeed_number') and preceding-sibling::p[contains(text(), 'Выполнено за все время')]]")
    COUNTER_TODAY_ORDER = (By.XPATH, "//p[contains(@class, 'OrderFeed_number') and preceding-sibling::p[contains(text(), 'Выполнено за сегодня')]]")
    IN_WORK = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li")
    BUTTON_ORDER = (By.XPATH, ".//button[text()='Оформить заказ']")
    NUMBER_OF_ORDER = (By.XPATH, ".//h2[contains(@class, 'Modal_modal__title')]")
    BUTTON_CLOSE_MODAL = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")
    ORDER_LOADER_IMG = (By.XPATH, ".//img[contains(@class, 'Modal_modal__loading')]")
    MODAL_OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay')]")
    TEXT_IN_WORK = (By.XPATH, ".//li[contains(@class, 'text text_type_digits-default')]")
    

class AuthorizeUser:   
    BUTTON_LOGIN_TO_ACCOUNT = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    FIELD_EMAIL = (By.XPATH, ".//input[@name='name']")
    FIELD_PASSWORD = (By.XPATH, ".//input[@name='Пароль']")
    BUTTON_LOGIN = (By.XPATH, ".//button[text()='Войти']")
