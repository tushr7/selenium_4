from selenium import webdriver
import time
import base64
import urllib.parse
import os
from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

#clicks, screenshots, waits, scrolls, alerts, cookies, frames, windows, tabs, locators, actions, exceptions, errors, logs, etc.


# Create a new Chrome browser instance
driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5500/common_stuff/test_elements.html")
print(driver.title)

# Implicit Wait
'''Global wait - it will wait unitl given time for any element to be present before throwing and exception'''
# driver.implicitly_wait(10)

# Window management

# driver.set_page_load_timeout(10)
# driver.set_script_timeout(10)
# driver.set_window_position(0, 0)
# driver.set_window_size(1920, 1080)
# driver.maximize_window()
# driver.fullscreen_window()
# driver.minimize_window()
# driver.forward()
# driver.back()
# driver.refresh()

# Explicit Wait
'''Usefuel to handle dynamic page loads, various Expected Conditions to suit specific waiting needs,
more efficient than time.sleep(),
they only wait as long as necessary for the condition to be met, avoiding unnecessary delays in test execution.
IF both mixed waits are applied it lead to inefficiency by increasing execution time.
'''
wait = WebDriverWait(driver, timeout=12)

# Single Click
wait.until(EC.element_to_be_clickable((By.ID, "single-click"))).click()

# Double Click
webdriver.ActionChains(driver).double_click(
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='double-click']")))).perform()

# Checkbox
wait.until(EC.element_to_be_clickable((By.ID, "checkbox-toggle"))).click()
wait.until(EC.element_to_be_clickable((By.ID, "checkbox-toggle"))).click()

# Alerts
wait.until(EC.element_to_be_clickable((By.ID, "alert-btn"))).click()
driver.switch_to.alert.dismiss()
wait.until(EC.element_to_be_clickable((By.ID, "alert-btn"))).click()
driver.switch_to.alert.accept()

wait.until(EC.element_to_be_clickable((By.ID, "confirm-btn"))).click()
driver.switch_to.alert.accept()
wait.until(EC.element_to_be_clickable((By.ID, "confirm-btn"))).click()
driver.switch_to.alert.dismiss()

wait.until(EC.element_to_be_clickable((By.ID, "prompt-btn"))).click()
alert = driver.switch_to.alert
time.sleep(0.5)
alert.send_keys("test")
time.sleep(0.5)
alert_text = alert.text
driver.switch_to.alert.accept()
print(f"Alert message: {alert_text}")

# wait.until(EC.element_to_be_clickable((By.ID, "prompt-btn"))).click()
# driver.switch_to.alert.dismiss()

# Cookie
wait.until(EC.element_to_be_clickable((By.ID, "set-cookie"))).click()
wait.until(EC.element_to_be_clickable((By.ID, "read-cookie"))).click()
cookie = driver.get_cookie("selenium_test")
print(cookie)

# iFrame
wait.until(EC.element_to_be_clickable((By.ID, "sample-frame"))).click()
driver.switch_to.frame("sample-frame") # OR driver.switch_to.frame(0)
print(driver.find_element(By.ID, "frame-text").text)
driver.switch_to.parent_frame()

# New Tab 
# selenium.dev/documentation/webdriver/interactions/windows
original_window = driver.current_window_handle
wait.until(EC.element_to_be_clickable((By.ID, "new-tab"))).click()
for window_handle in driver.window_handles:
    if window_handle != original_window:
        driver.switch_to.window(window_handle)
        driver.execute_script("document.body.style.background = 'royalblue'")
        time.sleep(0.8)
        break
    

driver.close()
driver.switch_to.window(original_window)


# New Window
wait.until(EC.element_to_be_clickable((By.ID, "new-window"))).click()
for window_handle in driver.window_handles:
    if window_handle != original_window:
        driver.switch_to.window(window_handle)
        driver.execute_script("document.body.style.background = 'red'")
        time.sleep(1)
        # ScreenShot
        driver.save_screenshot("file_upload.png")
        break
   

driver.close()
driver.switch_to.window(original_window)

# Locators
wait.until(EC.element_to_be_clickable((By.ID, "locators"))).click()

# Actions
wait.until(EC.element_to_be_clickable((By.ID, "actions"))).click()


# --- Move the draggable element using ActionChains ---
draggable = driver.find_element(By.ID, "draggable")
drag_area = driver.find_element(By.ID, "drag-area")

time.sleep(2)
actions = webdriver.ActionChains(driver)
# Click and hold, move by offset, and release inside drag area
# actions.click_and_hold(draggable).move_by_offset(8, 7).move_to_element(drag_area).release().perform()

# Alternatively, you can do:
actions.drag_and_drop(draggable, drag_area).perform()

# Verify the draggable is now a child of drag-area (it will succeed if JS allowed drop)
print("Draggable moved. Parent ID:", draggable.find_element(By.XPATH, "..").get_attribute("id"))


# Exceptions
try:
    # Try clicking the button and then an element that does not exist to raise an exception
    wait.until(EC.element_to_be_clickable((By.ID, "detach-btn"))).click()
    # Attempt to interact with a button that is hidden to trigger ElementNotInteractableException
    try:
        driver.find_element(By.ID, "hidden-btn").click()
    except Exception as e:
        print("Handled hidden button error:", e)
    # Attempt to interact with a stale element if possible
    try:
        stale_elem = driver.find_element(By.ID, "detach-btn")
        # By now, it should have been removed
        stale_elem.click()
    except Exception as e:
        print("Handled stale element error:", e)
except Exception as exc:
    print("General exception handling for exception section:", exc)


# Logs
wait.until(EC.element_to_be_clickable((By.ID, "logs"))).click()
print("printing browser console logs now...")
# Print browser console logs if available
try:
    logs = driver.get_log("browser")
    if logs:
        for entry in logs:
            print(f"{entry['level']}: {entry['message']}")
    else:
        print("No browser console logs found.")
except Exception as e:
    print("Could not retrieve browser logs:", e)

# --- File Upload ---
# Prepare a test file for upload

# Path to the file to be uploaded
test_file = Path("file_upload.png").resolve()
assert test_file.exists(), f"Test file not found: {test_file}"

# Locate the file input element
file_input = driver.find_element(By.ID, "file-input")

# Upload the file by sending its absolute path to the input element
file_input.send_keys(str(test_file))

# Optionally, verify upload status text on the page
status_span = driver.find_element(By.ID, "file-upload-status")
wait.until(lambda d: "Selected:" in status_span.text)

time.sleep(5)
print("Upload status:", status_span.text)
assert test_file.name in status_span.text


# --- File Download ---
# Click the download link to trigger file download
download_link = driver.find_element(By.ID, "download-link")
download_url = download_link.get_attribute("href")
download_filename = download_link.get_attribute("download") or "example.txt"
download_path = Path(download_filename).resolve()

# Download file content through driver or requests
try:
    if download_url.startswith("data:"):
        # Parse base64 or urlencoded data
        header, encoded = download_url.split(",", 1)
        if ";base64" in header:
            file_bytes = base64.b64decode(encoded)
        else:
            file_bytes = urllib.parse.unquote_to_bytes(encoded)
        with open(download_path, "wb") as out_f:
            out_f.write(file_bytes)
    else:
        # Fallback: click link to trigger browser download (won't work if not handled)
        download_link.click()
        # Wait for file to appear in default download location if configured
        time.sleep(2)
        # Optionally: check in the downloads folder or elsewhere
    print(f"Downloaded file written to: {download_path}")
except Exception as e:
    print("Download failed:", e)

# Optionally, read back the downloaded content and print part of it
if download_path.exists():
    with open(download_path, "r", encoding="utf-8") as f:
        content = f.read()
        print("Downloaded file content (first 50 chars):", content[:50])
    # Clean up after download
    try:
        # download_path.unlink()
        print("End")
    except Exception:
        pass


# Clean up temporary file
try:
    # test_file.unlink()
    print("file.png")
except Exception:
    pass


# wait.until(EC.element_to_be_clickable((By.ID, "search_button_homepage")))
# driver.find_element(By.ID, "search_button_homepage").click()
# driver.find_element(By.NAME, "q").send_keys("Selenium with Python")
# driver.find_element(By.NAME, "btnK").click()
# time.sleep(10)



driver.quit()   