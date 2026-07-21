from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get('https://testautomationpractice.blogspot.com/')


driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.find_element(By.XPATH, "//input[@id='datepicker']").click()
wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@id='ui-datepicker-div']")))
driver.execute_script("window.scrollBy(0, 300);")

#select month and year December 2026
while True:
    month = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-month']").text
    year = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    print("Current month & year:", month, year)
    if month == "December" and year == "2026":
        break
    driver.find_element(By.XPATH, "//span[@class='ui-icon ui-icon-circle-triangle-e']").click()

#select day 25
days = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//a")
for day in days:
    if day.text == "25":
        day.click()
        break

print("Selected date:", driver.find_element(By.XPATH, "//input[@id='datepicker']").get_attribute("value"))    
time.sleep(5)
driver.quit()
