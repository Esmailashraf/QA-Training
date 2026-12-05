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

# Day3
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select

# driver=webdriver.Chrome()

# driver.get("https://the-internet.herokuapp.com/dropdown")

# dropdown=Select(driver.find_element(By.ID,  "dropdown"))

# # first way for selecting an option
# # dropdown.select_by_visible_text("Option 1")

# # second way for selecting an option
# # print(dropdown.select_by_value("2"))

# # third way for selecting an option and index is starting from 0
# # print(dropdown.select_by_index(1))
# print(dropdown.first_selected_option.text)

# driver.quit()

# deal with multiple windows
# from selenium import webdriver 
# from selenium.webdriver.common.by import By

# driver=webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/windows")

# main_window=driver.current_window_handle

# # click on the link to open a new window
# driver.find_element(By.LINK_TEXT,"Click Here").click()


# get_windows=driver.window_handles


# # switch to the new window
# for window in get_windows:
#     if window != main_window:
#         driver.switch_to.window(window)
#         break

# print(driver.title)

# driver.close()

# # switch back to the main window
# driver.switch_to.window(main_window)

# print(driver.title)

# driver.quit()

# dealing with alerts
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.alert import Alert
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# driver=webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/javascript_alerts")

# click on the alert button     
# button1=driver.find_element(By.XPATH,"//button[@onclick='jsAlert()']").click()

# wait=WebDriverWait(driver,10)
# alert=wait.until(EC.alert_is_present())
# alert_text=alert.text
# print(alert_text)
# alert.accept()
# driver.quit()


# # Second Alert: Confirmation Alert (OK / Cancel)

# # 1. Initialize explicit wait
# wait = WebDriverWait(driver, 10)

# # 2. Locate the confirmation button
# confirm_button = driver.find_element(
#     By.XPATH,
#     "//button[@onclick='jsConfirm()']"
# )

# # 3. Click the button to trigger the alert
# confirm_button.click()

# # 4. Wait until the alert appears
# alert = wait.until(EC.alert_is_present())

# # 5. Get and print alert text
# alert_text = alert.text
# print("Alert Message:", alert_text)

# # 6. Accept the alert (OK)
# alert.accept()

# # 7. Verify the confirmation result
# confirmation_message = driver.find_element(
#     By.ID,
#     "result"
# ).text

# print("Confirmation Result:", confirmation_message)

# third Alert: Prompt Alert (Input Text)
# button3 = driver.find_element(
#     By.XPATH,
#     "//button[@onclick='jsPrompt()']"
# )
# button3.click()
# alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
# alert.send_keys("Hello, this is a test input!")
# alert.accept()
# assert "You entered: Hello, this is a test input!" in driver.find_element(By.ID, "result").text
# print("Prompt Result:", driver.find_element(By.ID, "result").text)
