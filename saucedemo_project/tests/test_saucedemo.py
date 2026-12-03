import pytest
import allure
from models.user import User
from pages.login_page import LoginPage


INVALID_CREDENTIALS = [
    pytest.param("invalid_user", "secret_sauce", id="invalid_login"),
    pytest.param("standard_user", "wrong_pass", id="invalid_password"),
    pytest.param("", "", id="empty_fields"),
]


@allure.feature("Авторизация")
class TestLogin:

    @allure.title("Успешный вход стандартного пользователя")
    @allure.story("Позитивный сценарий")
    def test_valid_login(self, driver, standard_user):
        inventory_page = LoginPage(driver).load().login(standard_user)
        assert inventory_page.is_loaded(), "Каталог товаров не загрузился"


    @allure.title("Вход заблокированного пользователя запрещён")
    @allure.story("Негативный сценарий: блокировка аккаунта")
    def test_locked_user_login(self, driver, locked_user):
        login_page = LoginPage(driver).load()
        login_page.login(locked_user)
        error_text = login_page.get_error_text()
        assert "locked out" in error_text.lower(), (
            f"Ожидали сообщение о блокировке, получили: {error_text!r}"
        )


    @pytest.mark.parametrize("username, password", INVALID_CREDENTIALS)
    @allure.title("Негативный вход: {username} / {password}")
    @allure.story("Негативный сценарий: неверные данные")
    def test_invalid_login(self, driver, username, password):
        login_page = LoginPage(driver).load()
        login_page.login(User(username, password))
        assert login_page.get_error_text() != ""


@allure.feature("Корзина")
class TestCart:

    @pytest.mark.parametrize(
        "item_name",
        ["Sauce Labs Backpack", "Sauce Labs Bike Light"],
        ids=["backpack", "bike_light"],
    )
    @allure.title("Добавление одного товара: {item_name}")
    def test_add_single_item(self, driver, standard_user, item_name):
        inventory_page = LoginPage(driver).load().login(standard_user)
        inventory_page.add_item_to_cart(item_name)
        assert inventory_page.get_cart_count() == 1


    @allure.title("Добавление нескольких товаров в корзину")
    def test_add_multiple_items(self, driver, standard_user):
        inventory_page = LoginPage(driver).load().login(standard_user)
        (
            inventory_page
            .add_item_to_cart("Sauce Labs Backpack")
            .add_item_to_cart("Sauce Labs Bolt T-Shirt")
        )
        assert inventory_page.get_cart_count() == 2


    @allure.title("Переход в корзину и проверка состава")
    def test_go_to_cart(self, driver, standard_user):
        cart_page = (
            LoginPage(driver)
            .load()
            .login(standard_user)
            .add_item_to_cart("Sauce Labs Backpack")
            .go_to_cart()
        )
        assert cart_page.is_loaded()
        assert cart_page.get_items_count() == 1


@allure.feature("Навигация и выход")
class TestNavigation:

    @allure.title("Выход из системы возвращает на страницу логина")
    def test_logout(self, driver, standard_user):
        login_page = LoginPage(driver).load().login(standard_user).logout()
        assert login_page.is_loaded(), "Не вернулись на страницу логина"


    @allure.title("Демонстрация Chain of Invocations: логин → корзина → товар")
    def test_chain_of_invocations(self, driver, standard_user):
        cart_page = (
            LoginPage(driver)
            .load()
            .login(standard_user)
            .add_item_to_cart("Sauce Labs Onesie")
            .go_to_cart()
        )
        assert cart_page.is_loaded()
        assert cart_page.get_items_count() == 1