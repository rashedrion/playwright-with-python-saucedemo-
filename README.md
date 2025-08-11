# Saucedemo Playwright Automation (Python POM)

## 📌 Description
This project automates the following flow on [saucedemo.com](https://www.saucedemo.com/) using **Playwright with Python** and the **Page Object Model (POM)**:

1. Login
2. Sort products by Name
3. Sort products by Price
4. Add three products to cart
5. Remove the 2nd product from cart
6. Checkout successfully
7. Logout

## 📂 Project Structure
```
pages/          → Page Object classes
tests/          → Test scripts
conftest.py     → Pytest fixture for Playwright
requirements.txt→ Dependencies
README.md       → Setup & run instructions
```

## ⚙️ Installation & Setup
```bash
# Clone the repo
git clone <repo_url>
cd saucedemo_playwright

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

## ▶️ Run the Test
```bash
pytest tests/test_saucedemo_flow.py
```

## 🛠 Tech Stack
- Python
- Playwright
- Pytest
- Page Object Model
