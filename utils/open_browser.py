from selenium import webdriver


def create_driver(url: str):
    print(f"Создание браузера и открытие сайта: {url}")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    return driver
