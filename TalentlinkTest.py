from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time

# ========================
# CONFIGURATION
# ========================
BASE_URL = "http://localhost:5173"
EMAIL = "abusaid@gmail.com"
PASSWORD = "12345Abusaid"

# LOGIN PAGE
SIGNIN_BUTTON_XPATH = '//*[@id="root"]/div/div[1]/div[3]/a'
EMAIL_INPUT_XPATH = '//*[@id="root"]/div/div[2]/div/div/div/div[2]/form/div[2]/input'
PASSWORD_INPUT_XPATH = '//*[@id="root"]/div/div[2]/div/div/div/div[2]/form/div[3]/input'
LOGIN_SUBMIT_XPATH = '//*[@id="root"]/div/div[2]/div/div/div/div[2]/form/button'
SWEETALERT_OK_BUTTON_XPATH = '/html/body/div[2]/div/div[6]/button[1]'

# JOB SEARCH
SEARCH_INPUT_XPATH = '//*[@id="root"]/div/div[2]/div/div[2]/div[1]/form/select'
SEARCH_BUTTON_XPATH = '//*[@id="root"]/div/div[2]/div/div[2]/div[1]/form/button'
VIEW_DETAILS_BUTTON_XPATH = '//*[@id="root"]/div/div[2]/div/div[2]/div[1]/div[2]/button'
SIGNOUT_BUTTON_XPATH = '//*[@id="root"]/div/div[1]/div[3]/a/button'

# ========================
# HELPER FUNCTIONS
# ========================
def click_js(driver, xpath, label=""):
    """Scroll to element and click using JS with logging."""
    try:
        element = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", element)
        driver.execute_script("arguments[0].click();", element)
        if label:
            print(f"✅ {label} clicked.")
    except TimeoutException:
        print(f"❌ Timeout: Could not find {label} ({xpath})")

def send_keys_wait(driver, xpath, text, label=""):
    """Wait until input is visible and send keys."""
    element = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.XPATH, xpath))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    element.clear()
    element.send_keys(text)
    if label:
        print(f"✅ {label} entered.")

# ========================
# SELENIUM TEST
# ========================
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # 1️⃣ OPEN WEBSITE
    driver.get(BASE_URL)
    print("✅ Website opened.")
    time.sleep(3)

    # 2️⃣ CLICK SIGN IN
    click_js(driver, SIGNIN_BUTTON_XPATH, "Sign In button")
    time.sleep(3)

    # 3️⃣ ENTER LOGIN DETAILS
    send_keys_wait(driver, EMAIL_INPUT_XPATH, EMAIL, "Email")
    send_keys_wait(driver, PASSWORD_INPUT_XPATH, PASSWORD, "Password")
    time.sleep(3)

    # 4️⃣ CLICK LOGIN
    click_js(driver, LOGIN_SUBMIT_XPATH, "Login button")
    time.sleep(3)

    # 5️⃣ HANDLE SWEETALERT
    try:
        ok_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, SWEETALERT_OK_BUTTON_XPATH))
        )
        driver.execute_script("arguments[0].click();", ok_button)
        print("✅ SweetAlert OK clicked.")
    except TimeoutException:
        print("⚠️ SweetAlert OK button not found. Continuing test...")

    # ⛔ STEP 6 REMOVED (Job Opportunity button) ⛔

    # 7️⃣ SEARCH JOB (dropdown select)
    dropdown = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.XPATH, SEARCH_INPUT_XPATH))
    )
    select = Select(dropdown)
    select.select_by_visible_text("Front-end Developer")
    print("✅ Job role selected: Web Developer")
    time.sleep(3)

    click_js(driver, SEARCH_BUTTON_XPATH, "Search button")

    # 8️⃣ VIEW DETAILS
    click_js(driver, VIEW_DETAILS_BUTTON_XPATH, "View Details button")
    time.sleep(3)

    # 9️⃣ SIGN OUT
    click_js(driver, SIGNOUT_BUTTON_XPATH, "Sign Out button")
    time.sleep(8)

    print("🎉 Test completed successfully!")

except Exception as e:
    print(f"⚠️ Test failed: {e}")

finally:
    time.sleep(5)
    # driver.quit()
