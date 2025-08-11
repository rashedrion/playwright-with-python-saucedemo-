# from pages.base_page import BasePage

# class CheckoutPage(BasePage):
#     first_name = "#first-name"
#     last_name = "#last-name"
#     postal_code = "#postal-code"
#     continue_button = "#continue"

#     async def fill_checkout_info(self, fname, lname, zip_code):
#         await self.fill(self.first_name, fname)
#         await self.fill(self.last_name, lname)
#         await self.fill(self.postal_code, zip_code)
#         await self.click(self.continue_button)

import asyncio
from pages.base_page import BasePage
class CheckoutPage(BasePage):
    first_name = "#first-name"
    last_name = "#last-name"
    postal_code = "#postal-code"
    continue_button = "#continue"

    async def slow_type(self, selector, text, delay=0.2):
        # Clear existing text first
        await self.page.fill(selector, "")  # assuming self.page is Playwright page
        for char in text:
            await self.page.type(selector, char)
            await asyncio.sleep(delay)

    async def fill_checkout_info(self, fname, lname, zip_code):
        await self.slow_type(self.first_name, fname)
        await self.slow_type(self.last_name, lname)
        await self.slow_type(self.postal_code, zip_code)
        await self.click(self.continue_button)
