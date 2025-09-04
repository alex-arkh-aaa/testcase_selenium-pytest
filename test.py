import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = 'https://www.saucedemo.com/'
USERNAME = 'standard_user'
PASSWORD = 'secret_sauce'

class TestSauceDemo:
    
    @allure.feature("Аутентификация пользователя")
    @allure.story("Успешный вход в систему")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_login(self, driver):
        with allure.step("1. Открыть страницу логина"):
            driver.get(BASE_URL)
            assert "Swag Labs" in driver.title
        
        with allure.step("2. Ввести логин"):
            username_field = driver.find_element(By.ID, "user-name")
            username_field.clear()
            username_field.send_keys(USERNAME)
        
        with allure.step("3. Ввести пароль"):
            password_field = driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(PASSWORD)
        
        with allure.step("4. Нажать кнопку Login"):
            login_button = driver.find_element(By.ID, "login-button")
            login_button.click()
        
        with allure.step("5. Проверить страницу с товарами"):
            wait = WebDriverWait(driver, 10)
            products_title = wait.until(
                EC.visibility_of_element_located((By.CLASS_NAME, "title"))
            )
            
            # Проверяем заголовок
            assert products_title.text == "Products"
            
            # Проверяем, что есть товары
            inventory_items = driver.find_elements(By.CLASS_NAME, "inventory_item")
            assert len(inventory_items) > 0, "Нет товаров на странице"
            
            allure.attach(f"Найдено товаров: {len(inventory_items)}", 
                         "Количество товаров", allure.attachment_type.TEXT)
    
    @allure.feature("Выход из системы")
    @allure.story("Выход залогиненного пользователя")
    @allure.severity(allure.severity_level.NORMAL)
    def test_logout(self, driver):
        with allure.step("1. Выполнить вход в систему"):
            driver.get(BASE_URL)
            driver.find_element(By.ID, "user-name").send_keys(USERNAME)
            driver.find_element(By.ID, "password").send_keys(PASSWORD)
            driver.find_element(By.ID, "login-button").click()
            
            WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.CLASS_NAME, "title"))
            )
        
        with allure.step("2. Открыть меню"):
            menu_button = driver.find_element(By.ID, "react-burger-menu-btn")
            menu_button.click()
        
        with allure.step("3. Нажать кнопку выхода"):
            logout_link = WebDriverWait(driver, 2).until(
                EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
            )
            logout_link.click()
        
        with allure.step("4. Проверить, что вернулись на страницу логина"):
            login_button = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "login-button"))
            )
            
            assert login_button.is_displayed()
            assert "Swag Labs" in driver.title