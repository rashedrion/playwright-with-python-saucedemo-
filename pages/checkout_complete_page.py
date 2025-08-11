from pages.base_page import BasePage

class CheckoutCompletePage(BasePage):
    menu_button = "#react-burger-menu-btn"
    logout_link = "#logout_sidebar_link"

    async def logout(self):
        await self.click(self.menu_button)
        await self.page.wait_for_selector(self.logout_link)
        await self.click(self.logout_link)
