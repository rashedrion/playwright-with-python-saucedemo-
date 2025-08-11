import pytest
import asyncio
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage

@pytest.mark.asyncio
async def test_saucedemo_flow(page):
    base_url = "https://www.saucedemo.com/"

    # Login
    login_page = LoginPage(page)
    await login_page.goto(base_url)
    await login_page.login("standard_user", "secret_sauce")
    await asyncio.sleep(2)  # 2 second delay

    # Sort by Name (A to Z)
    inventory_page = InventoryPage(page)
    await inventory_page.sort_by("az")
    await asyncio.sleep(2)

    # Sort by Price (High to Low)
    await inventory_page.sort_by("hilo")
    await asyncio.sleep(2)

    # Add first 3 products
    await inventory_page.add_products(3)
    await asyncio.sleep(3)

    # Go to cart
    await inventory_page.go_to_cart()
    await asyncio.sleep(3)

    # Remove 2nd product
    cart_page = CartPage(page)
    await cart_page.remove_product(1)
    await asyncio.sleep(3)

    # Checkout
    await cart_page.checkout()
    await asyncio.sleep(2)

    # Fill checkout info
    checkout_page = CheckoutPage(page)
    await checkout_page.fill_checkout_info("Rashedujjaman", "Rion", "12345")
    await asyncio.sleep(2)

    # Finish checkout
    checkout_overview = CheckoutOverviewPage(page)
    await checkout_overview.finish_checkout()
    await asyncio.sleep(2)

    # Logout
    checkout_complete = CheckoutCompletePage(page)
    await checkout_complete.logout()
    await asyncio.sleep(2)
    
