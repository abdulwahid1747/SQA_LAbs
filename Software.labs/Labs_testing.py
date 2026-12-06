
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Abdul")

last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Wahid")

email = driver.find_element(By.ID, "userEmail")
email.send_keys("abdul.wahid@example.com")

driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
).click()


mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03002020200")

assert first_name.get_attribute("value") == "Abdul"
assert last_name.get_attribute("value") == "Wahid"
assert email.get_attribute("value") == "abdul.wahid@example.com"
assert mobile.get_attribute("value") == "03001234567"

assert driver.find_element(
    By.ID, "gender-radio-1"
).is_selected()

print("First Name: Verified")
print("Last Name: Verified")
print("Email: Verified")
print("Gender: Male - Verified")
print("Mobile Number: Verified")
print("All values verified successfully!")

driver.quit()
