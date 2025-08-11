from pages.base_page import BasePage

class CheckoutOverviewPage(BasePage):
    finish_button = "#finish"

    async def finish_checkout(self):
        await self.click(self.finish_button)
