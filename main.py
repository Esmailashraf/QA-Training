# Day1
# from selenium import webdriver
# # create a new instance of the Chrome driver
# driver=webdriver.Chrome()

# # open the url
# driver.get("https://www.selenium.dev/")

# # get title of the page
# print(driver.title)

# # close browser
# driver.quit()

# Day2
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# # create a new instance of the Chrome driver
# driver=webdriver.Chrome()

# # open the url
# driver.get("https://the-internet.herokuapp.com/login?utm_source=chatgpt.com")

# username =driver.find_element(By.ID, "username")
# username.send_keys("esmail")

# password=driver.find_element(By.NAME, "password")
# password.send_keys("esmail")

# login_button=driver.find_element(By.CLASS_NAME, "radius")
# login_button.click()

# message=driver.find_element(By.ID, "flash")
# assert "Your username is invalid!" in message.text

# print(message.text)


# driver.quit()

