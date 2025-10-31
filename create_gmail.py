python
import os
import random
import string
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def create_gmail_account():
    # Set up the Selenium WebDriver
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    # Navigate to the Gmail sign-up page
    driver.get('https://accounts.google.com/signup')

    # Fill in the sign-up form
    first_name = generate_random_string(6)
    last_name = generate_random_string(6)
    username = generate_random_string(8)
    password = generate_random_string(12)

    driver.find_element(By.NAME, 'firstName').send_keys(first_name)
    driver.find_element(By.NAME, 'lastName').send_keys(last_name)
    driver.find_element(By.NAME, 'Username').send_keys(username)
    driver.find_element(By.NAME, 'Passwd').send_keys(password)
    driver.find_element(By.NAME, 'ConfirmPasswd').send_keys(password)

    # Submit the form
    driver.find_element(By.XPATH, '//*[@id="accountDetailsNext"]').click()
    time.sleep(2)

    # Handle the phone number verification (you might need to use a service like Twilio or a burner number)
    # This part is tricky and might require manual intervention or additional services

    # Extract the created email
    email = f"{username}@gmail.com"

    # Close the browser
    driver.quit()

    return email, password

if __name__ == "__main__":
    email, password = create_gmail_account()
    print(f"Created Gmail: {email}")
    print(f"Password: {password}")
