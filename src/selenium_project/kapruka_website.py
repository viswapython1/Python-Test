from selenium import webdriver
#
# # create instance of webdriver
# driver = webdriver.Chrome()
#
# # launch application
# driver.get("https://www.kapruka.com/")
# driver.implicitly_wait(5)
#
# # get page title
# print("Page title is: " + driver.title)
#
# # quitting browser
# #driver.quit

from selenium import webdriver
import time

# Create browser object
driver = webdriver.Chrome()

# Open website
driver.get("https://www.kapruka.com/")

# Maximize window
driver.maximize_window()

# Wait 10 seconds so you can see the site
time.sleep(10)

# Close browser
driver.quit()
