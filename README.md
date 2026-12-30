# Sauce-Demo-Automation-Testing
Python - Selenium Automation Testing for an Online Shopping Store

Automated tests for [Sauce Demo](https://www.saucedemo.com), a practice online shop.
This is a personal project I built to learn test automation.

# Live Video Demo of Automation Test 
 
https://github.com/user-attachments/assets/f810566a-a618-4f62-ae94-66b72d1ad4e1

#Jenkins Live Video Full Automation Testing 

https://github.com/user-attachments/assets/f5ac66f7-9283-4f73-b897-f5aafc7144f5








## Tools
- Python
- Selenium
- Jenkins

## What is tested
- Wrong password is refused
- Locked user is refused
- Valid login opens the Products page
- Adding a product to the cart
- Removing a product from the cart

## How to run
1. Install Python and Google Chrome
2. Install Selenium:

```
pip install selenium
```

3. Run the tests:

```
python sauce_demo.py
```

## What I learned
- Start each test from a fresh page, so one test doesn't affect the next
- Check the real error message instead of guessing it
- Use headless Chrome so the tests can run in Jenkins

## Next tests
- Completing an order
- Checkout with an empty postal code
- Logging out


