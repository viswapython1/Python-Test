from  selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
driver.implicitly_wait(2)

driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("admin123")
driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()
act_title=driver.title
exp_title="OrangeHRM"
print("exp_title:", exp_title)
print("act_title:", act_title)
#driver.quit()

if act_title == exp_title:
    print("login successfully")
else:
    print("login failed")

driver.close()
driver.quit()
