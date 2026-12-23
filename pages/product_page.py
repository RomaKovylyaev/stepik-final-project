from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        button.click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_product_added_to_basket(self, expected_name=None):
        if expected_name is None:
            expected_name = self.get_product_name()
        message_name = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME
        ).text
        assert expected_name == message_name, (
            f"Expected product name '{expected_name}', got '{message_name}'"
        )

    def should_be_basket_total_equal_product_price(self, expected_price=None):
        if expected_price is None:
            expected_price = self.get_product_price()
        basket_price = self.browser.find_element(
            *ProductPageLocators.BASKET_TOTAL_PRICE
        ).text
        assert expected_price == basket_price, (
            f"Expected basket total '{expected_price}', got '{basket_price}'"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message is presented, but should not be"
        )

    def should_be_disappeared_success_message(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message did not disappear"
        )
