from pages.base_page import BasePage

class LoginPage(BasePage):
    username_input = "#user-name"
    password_input = "#password"
    login_button = "#login-button"

    async def login(self, username, password):
        await self.fill(self.username_input, username)
        await self.fill(self.password_input, password)
        await self.click(self.login_button)
