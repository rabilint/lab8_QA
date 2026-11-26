# pylint: disable=no-name-in-module,not-callable
from behave import given, when, then
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@given('I open the Swag Labs login page')
def open_login_page(context):
    context.login_page = LoginPage(context.driver, "https://www.saucedemo.com/")
    context.login_page.open()


@when('I enter username "{user}" and password "{pwd}"')
def enter_credentials(context, user, pwd):
    context.login_page.enter_username(user)
    context.login_page.enter_password(pwd)


@when('I click the login button')
def click_login(context):
    context.login_page.click_login()


@then('I should be redirected to the inventory page')
def verify_redirect(context):
    assert "inventory.html" in context.driver.current_url
    inventory_page = InventoryPage(context.driver)
    assert inventory_page.get_title_text() == "Products"
