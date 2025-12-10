from selenium import webdriver #I don't whats wrong here with this warning;

driver = webdriver.Chrome()
driver.get("https://www.google.com")
print(driver.title)
driver.quit()