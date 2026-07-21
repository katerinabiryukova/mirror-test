from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
from selenium.webdriver import Keys
import time


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://text-compare.com/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)



text_area_1 = driver.find_element(By.XPATH, "//textarea[@name='text1']")
text_area_2 = driver.find_element(By.XPATH, "//textarea[@name='text2']")
print("text area are dispalyed", flush=True)

#copy-paste text from the first text area to the second using keyboard shortcuts
text_area_1.send_keys("Hello, this is a test.")
actions = ActionChains(driver)
actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
actions.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()
#actions.move_to_element(text_area_2).click().perform()
actions.key_down(Keys.TAB).perform()  # Move focus to the second text area
actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
time.sleep(5)

driver.quit()


