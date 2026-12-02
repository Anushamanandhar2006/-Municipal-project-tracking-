
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()

url = "https://project-tracking-system.mindriserstech.com/portal/login"
driver.get(url)
driver.maximize_window()

wait = WebDriverWait(driver, 15)

# Login
driver.find_element(
    By.XPATH, "//input[@placeholder='staff@info.gov.np']"
).send_keys("testuser@gmail.com")

driver.find_element(
    By.XPATH, "//input[@placeholder='Enter your password']"
).send_keys("ASDF1234@")

driver.find_element(
    By.XPATH, "//button[normalize-space()='Login']"
).click()

# Wait for dashboard
wait.until(EC.url_contains("/portal/dashboard"))

# Add New Project
add_project_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Add New Project']")
    )
)
add_project_btn.click()

# Add project details
driver.find_element(By.ID, "project-name").send_keys("QA project")
driver.find_element(By.ID, "project-ward").send_keys("Ward 01 - Kathmandu")
driver.find_element(By.ID, "project-category").send_keys("Drainage")
driver.find_element(By.ID, "project-description").send_keys("water supply")
driver.find_element(By.ID, "project-budget").send_keys("4596550")
driver.find_element(By.ID, "project-contractor").send_keys("mindrisers")
driver.find_element(By.ID, "project-department").send_keys("water supply")
driver.find_element(By.ID, "project-start-date").send_keys("9/2/2008")
driver.find_element(By.ID, "project-location").send_keys("maitighar")
driver.find_element(By.ID, "project-contract-amount").send_keys("2025600")
driver.find_element(By.ID, "project-completion-date").send_keys("12/8/2028")
driver.find_element(By.ID, "project-initial-status").send_keys("tendered")
driver.find_element(By.ID, "project-latitude").send_keys("27.28")
driver.find_element(By.ID, "project-longitude").send_keys("58.29")

# Scroll down
driver.execute_script(
    "window.scrollTo(0, document.body.scrollHeight)"
)

# Image upload
image = wait.until(
    EC.presence_of_element_located((By.ID, "project-image"))
)

image.send_keys(
    r"C:\Users\LENOVO\Pictures\Screenshots\Screenshot 2026-11-25 111043.png"
)

time.sleep(2)
print("Image selected:", image.get_attribute("value"))

# Save Project
save_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(normalize-space(.), 'Save Project')]")
    )
)
save_btn.click()

time.sleep(5)

# Edit the newly created QA project

# Edit QA Project
edit_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH,
         "//*[normalize-space()='QA project']/following::button[normalize-space()='Edit'][1]")
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    edit_btn
)

edit_btn.click()

print("QA project Edit form opened")

# Update Project Name
project_name = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//input[@placeholder='Enter project name']")
    )
)

project_name.clear()
project_name.send_keys("Automation QA Project")

# Update Supervising Engineer
engineer = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//input[@placeholder='Enter supervising engineer']")
    )
)

engineer.clear()
engineer.send_keys("Automation Tools")

# Check entered values
print("Project Name:", project_name.get_attribute("value"))
print("Engineer:", engineer.get_attribute("value"))

# Save Changes
save_changes_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Save Changes']")
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    save_changes_btn
)

save_changes_btn.click()

# Wait for form to close
wait.until(
    EC.invisibility_of_element_located(
        (By.XPATH, "//button[normalize-space()='Save Changes']")
    )
)

print("Project updated and form closed!")

time.sleep(5)

# Logout Functionality
# Find Logout button
logout_btn = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//button[contains(@class,'admin-side-link') and contains(.,'Logout')]")
    )
)

# Scroll to Logout
driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    logout_btn
)

time.sleep(2)

# Click Logout
wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(@class,'admin-side-link') and contains(.,'Logout')]")
    )
).click()

# Verify Logout
wait.until(EC.url_contains("/portal/login"))

print("Logout Successful!")

driver.quit()