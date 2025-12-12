from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
driver = webdriver.Chrome()  # or Firefox()
driver.get("https://www.google.com")
search = driver.find_element("name", "q")
search.send_keys("Python Web Scraping")
search.send_keys(Keys.RETURN)
time.sleep(2)  # wait for results to load
print(driver.title)
driver.quit()
