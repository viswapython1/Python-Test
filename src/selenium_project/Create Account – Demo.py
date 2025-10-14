from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.kapruka.com/")
print("✅ Website launched successfully!")

driver.implicitly_wait(0.5)
user_icon = driver.find_element(By.XPATH ,"//a[@aria-label='Login to Your Account']//*[name()='svg']").click()
driver.implicitly_wait(0.5)