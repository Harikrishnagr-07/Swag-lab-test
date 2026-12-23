from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException,TimeoutException as e
from openpyxl import load_workbook
import time
import pytest


workbook=load_workbook("saucedemo_username_password.xlsx")

login_sheet=workbook["Login"]
login_data=[]

for row in range(2,login_sheet.max_row+1):

    username=login_sheet.cell(row,1).value
    password=login_sheet.cell(row,2).value

    login_data.append((username,password))

customer_details=workbook["Customer_details"]
customer_data=[]

for row in range(2,customer_details.max_row+1):

    first_name=customer_details.cell(row,1).value
    last_name=customer_details.cell(row,2).value
    postal_code=customer_details.cell(row,3).value

    customer_data.append((first_name,last_name,postal_code))

workbook.close()

class Saucedemo:

    def __init__(self,driver):

        self.driver=driver
        self.wait=WebDriverWait(driver,10)

    def login(self,username,password):

        self.wait.until(EC.visibility_of_element_located((By.ID,"user-name"))).clear()

        self.wait.until(EC.visibility_of_element_located((By.ID,"user-name"))).send_keys(username)

        self.driver.find_element(By.NAME,"password").clear()
        self.driver.find_element(By.NAME,"password").send_keys(password)

        self.wait.until(EC.element_to_be_clickable((By.ID,"login-button"))).click()
        
    def add_cart(self):

        self.wait.until(EC.element_to_be_clickable((By.NAME,"add-to-cart-sauce-labs-backpack"))).click()

        self.wait.until(EC.element_to_be_clickable((By.NAME,"add-to-cart-sauce-labs-fleece-jacket"))).click()

    def open_cart(self):

        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()

    def continue_shopping(self):

        self.wait.until(EC.element_to_be_clickable((By.ID,"continue-shopping"))).click()

        self.wait.until(EC.visibility_of_element_located((By.ID,"add-to-cart-sauce-labs-onesie"))).click()
   
    def  checkout(self):

        self.wait.until(EC.element_to_be_clickable((By.NAME,"checkout"))).click()
        
    def customer_details(self,firstname,lastname,postal_code):

        self.wait.until(EC.visibility_of_element_located((By.ID,"first-name"))).clear()
        self.wait.until(EC.visibility_of_element_located((By.ID,"first-name"))).send_keys(firstname)

        self.wait.until(EC.visibility_of_element_located((By.ID,"last-name"))).clear()
        self.wait.until(EC.visibility_of_element_located((By.ID,"last-name"))).send_keys(lastname)

        self.wait.until(EC.visibility_of_element_located((By.NAME,"postalCode"))).clear()
        self.wait.until(EC.visibility_of_element_located((By.NAME,"postalCode"))).send_keys(postal_code)

        self.wait.until(EC.element_to_be_clickable((By.ID,"continue"))).click()
           
    def finish(self):

        self.wait.until(EC.element_to_be_clickable((By.ID,"finish"))).click()

    def back_to_home(self):

        self.wait.until(EC.element_to_be_clickable((By.ID,"back-to-products"))).click()

    def log_out(self):

        self.wait.until(EC.element_to_be_clickable((By.ID,"react-burger-menu-btn"))).click()

        self.wait.until(EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()

@pytest.mark.parametrize("username,password",login_data)

def test_login(username,password): 

    options=webdriver.ChromeOptions()
    prefs = {"credentials_enable_service": False,"profile.password_manager_enabled": False,"profile.password_manager_leak_detection": False}

    options.add_experimental_option("prefs", prefs)

    driver=webdriver.Chrome(options)
    try:

        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")
        obj=Saucedemo(driver)
    
        obj.login(username,password)  
        
        if "inventory.html" in driver.current_url:
            print(username,"logged in successfully.")
    
        '''
        else:
            error=driver.find_element(By.XPATH,"//*[@id='login_button_container']/div/form/div[3]/h3")
            print(username,error.text)
        '''

    except Exception as e:
        print(e)
        
    finally:
        driver.quit()

@pytest.mark.parametrize("firstname,lastname,postal_code",customer_data)
@pytest.mark.parametrize("username,password",login_data)
def test_customer(username,password,firstname,lastname,postal_code):

    options=webdriver.ChromeOptions()

    prefs = {"credentials_enable_service": False,"profile.password_manager_enabled": False,"profile.password_manager_leak_detection": False}
    
    options.add_experimental_option("prefs", prefs)
    
    driver=webdriver.Chrome(options)
    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")
        obj=Saucedemo(driver)

        obj.login(username,password)
        
        obj.add_cart()
        print("Items added to cart.")
        
        obj.open_cart()
        assert "cart.html" in driver.current_url
        print("Opened cart")

        obj.continue_shopping()
        assert "inventory.html" in driver.current_url
        print("Back to shopping...")

        wait=WebDriverWait(driver,10)
        obj.open_cart()

        items=wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"shopping_cart_link")))
        print("Items in carts: ",items.text)
        
        obj.checkout()
        print("Accessing checkout page.")
        
        obj.customer_details(firstname,lastname,postal_code)
        time.sleep(1)

        if "checkout-step-two.html" in driver.current_url:
            print(firstname,lastname,postal_code,"Customer Details filled successfully.")
            obj.finish()
            time.sleep(1)
            success=wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"complete-header")))
            assert success.text=="Thank you for your order!"
            print("Your order successfully placed!")
    
            obj.back_to_home()
            print("Back to home page")
            
            obj.log_out()
            print("Logout successful")

        '''  
        else:
            customer_error=driver.find_element(By.CSS_SELECTOR,"[data-test='error']").text
            assert customer_error!=""
            print("Customer Details Invalid : ",customer_error)
        '''

    except Exception as e:
        print(e)

    finally:
        driver.quit()
