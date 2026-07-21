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

driver= webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
#driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install())) 
driver.get('https://testautomationpractice.blogspot.com')
driver.maximize_window()

driver.find_element(By.XPATH, "(//input[@id='Wikipedia1_wikipedia-search-input'])[1]").send_keys("Selenium")
driver.find_element(By.XPATH, "(//input[@type='submit'])").submit()
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(., 'Selenium')]")))
search_results = driver.find_elements(By.XPATH, "//a[contains(., 'Selenium')]")
print("Number of search results:", len(search_results))
for result in search_results:
    result.click()

current_window = driver.current_window_handle

results_handles = driver.window_handles
for handle in results_handles:
    driver.switch_to.window(handle)
    print("Current title:", driver.title)

for handle in results_handles:
    driver.switch_to.window(handle)
    if handle != current_window:
        driver.close()
        #driver.switch_to.window(handle)

time.sleep(5)        
driver.quit()