from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import VALID_USER, VALID_PASS, INVALID_USER, INVALID_PASS


def test_page_opens(driver, base_url):
    driver.get(base_url)

    assert "Вход" in driver.title
    assert driver.find_element(By.ID, "loginForm").is_displayed()
    assert driver.find_element(By.ID, "username").is_displayed()
    assert driver.find_element(By.ID, "password").is_displayed()
    assert driver.find_element(By.ID, "loginBtn").is_displayed()
    assert not driver.find_element(By.ID, "logout").is_displayed()


def test_successful_login(driver, base_url):
    driver.get(base_url)
    driver.find_element(By.ID, "username").send_keys(VALID_USER)
    driver.find_element(By.ID, "password").send_keys(VALID_PASS)
    driver.find_element(By.ID, "loginBtn").click()
    # Ждём появления Logout — это признак успешного входа
    logout_btn = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "logout"))
    )
    assert logout_btn.is_displayed()
    # Проверим текст сообщения и его класс
    message = driver.find_element(By.ID, "message")
    assert message.text == f"Вы вошли как {VALID_USER}"
    assert "success" in message.get_attribute("class")

    # Форма должна быть скрыта
    assert not driver.find_element(By.ID, "loginForm").is_displayed()


def test_invalid_password(driver, base_url):
    driver.get(base_url)

    driver.find_element(By.ID, "username").send_keys(INVALID_USER)
    driver.find_element(By.ID, "password").send_keys(INVALID_PASS)
    driver.find_element(By.ID, "loginBtn").click()

    # Ждём, пока в #message появится текст ошибки
    message = WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "message")
        if d.find_element(By.ID, "message").text else False
    )
    assert message.text == "Неверный логин или пароль"
    assert "error" in message.get_attribute("class")
    assert not driver.find_element(By.ID, "logout").is_displayed()


def test_empty_fields(driver, base_url):
    driver.get(base_url)

    driver.find_element(By.ID, "loginBtn").click()

    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element(
            (By.ID, "message"), "Заполните все поля"
        )
    )
    assert "error" in driver.find_element(By.ID, "message").get_attribute("class")


def test_logout(driver, base_url):
    driver.get(base_url)

    # Сначала логинимся
    driver.find_element(By.ID, "username").send_keys(VALID_USER)
    driver.find_element(By.ID, "password").send_keys(VALID_PASS)
    driver.find_element(By.ID, "loginBtn").click()

    logout_btn = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "logout"))
    )

    # Выходим
    logout_btn.click()

    form = driver.find_element(By.ID, "loginForm")
    assert form.is_displayed()
    assert not driver.find_element(By.ID, "logout").is_displayed()
    assert driver.find_element(By.ID, "username").get_attribute("value") == ""
    assert driver.find_element(By.ID, "password").get_attribute("value") == ""
    assert driver.find_element(By.ID, "message").text == ""
