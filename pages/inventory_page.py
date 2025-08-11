from pages.base_page import BasePage

class InventoryPage(BasePage):
    sort_dropdown = ".product_sort_container"
    inventory_items = ".inventory_item"
    add_to_cart_buttons = "button.btn_inventory"
    cart_icon = ".shopping_cart_link"

    async def sort_by(self, value):
        await self.select_option(self.sort_dropdown, value)

    async def add_products(self, count):
        buttons = await self.page.query_selector_all(self.add_to_cart_buttons)
        for i in range(count):
            await buttons[i].click()

    async def go_to_cart(self):
        await self.click(self.cart_icon)
