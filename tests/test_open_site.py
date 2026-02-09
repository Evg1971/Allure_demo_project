from utils.open_browser import create_driver


def test_open_site():
    driver = create_driver("https://example.com")

    print("Проверка URL страницы")
    assert driver.current_url == "https://example.com/", "Провал!!! URL страницы не совпадает"
    print("URL страницы корректен")

    print("Проверка заголовка страницы")
    assert "Example Domain" in driver.title, "Провал!!!Заголовок страницы не совпадает"
    print("Заголовок страницы корректен")

    driver.quit()
