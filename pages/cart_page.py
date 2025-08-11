from pages.base_page import BasePage

class CartPage(BasePage):
    cart_items = ".cart_item"
    remove_buttons = "button.cart_button"
    checkout_button = "#checkout"

    async def remove_product(self, index):
        buttons = await self.page.query_selector_all(self.remove_buttons)
        await buttons[index].click()

    async def checkout(self):
        await self.click(self.checkout_button)
