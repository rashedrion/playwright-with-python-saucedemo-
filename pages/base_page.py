class BasePage:
    def __init__(self, page):
        self.page = page

    async def goto(self, url):
        await self.page.goto(url)

    async def click(self, selector):
        await self.page.click(selector)

    async def fill(self, selector, text):
        await self.page.fill(selector, text)

    async def select_option(self, selector, value):
        await self.page.select_option(selector, value)
