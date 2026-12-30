from selenium import webdriver
from selenium.webdriver.common.by import By



def login(driver, username, password): 
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def add_to_cart(driver): #Add to Cart Function to Automate whether the Items are Being Added to the Cart or Not 
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert count == "1", f"Cart should show 1 but shows {count}"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert item == "Sauce Labs Backpack", f"Wrong item in cart: {item}"

def remove_cart(driver):
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    driver.find_element(By.ID, "continue-shopping").click()

    button = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").text
    assert button == "Add to cart", f"BackPack was Not Removed from Cart {button}"


def check_login_error(driver, username, password, expected): #This Function is responsible for Checking Whether the error Message Displays when Wrong Credentials are Used / Entered
    driver.get("https://www.saucedemo.com")
    login(driver, username, password)
    message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text 
    assert expected in message, f"unexpected Message: {message}"
    


options = webdriver.ChromeOptions()
options.add_argument("--headless=new") #This Runs Chrome without Showing The Window 
options.add_argument("--window-size=1920,1080") #Sets the Size of the page to 1920 wide and 1080 Height
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)

try:
    driver.get("https://www.saucedemo.com") #This simply Tells Chrome to Go to this Website / Access this Url 

    check_login_error(driver,"standard_user", "wrong", "do not match")
    print("PASSED: invalid Login")

    check_login_error(driver, "locked_out_user", "secret_sauce", "locked out")
    print("PASSED: locked out User")


    driver.get("https://www.saucedemo.com")
    login(driver, "standard_user", "secret_sauce")
    
    heading = driver.find_element(By.CLASS_NAME, "title").text
    assert heading == "Products", f"Expected Products but got {heading}"
    print("PASSED: valid login")



    add_to_cart(driver)
    print("PASSED: Added to Cart")

    remove_cart(driver)
    print("PASSED: Removed from Cart")

    #input("Press Enter to close Chrome")
finally:
    driver.quit()