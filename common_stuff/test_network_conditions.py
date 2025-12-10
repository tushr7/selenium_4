"""
Script to test browser behavior under different network conditions using Selenium and Chrome DevTools.
This script demonstrates setting network throttling (slow 3G) and offline mode.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def test_network_conditions():
    # Set up Chrome options and enable DevTools
    chrome_options = Options()
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    # chrome_options.add_experimental_option("w3c", False)  # To ensure CDP compatibility 
    # Do not toggle legacy (non-W3C) mode; modern ChromeDriver rejects it

    driver = webdriver.Chrome(options=chrome_options)

    try:
        # 1. Go to a fast-loading site
        test_url = "https://www.youtube.com"
        driver.get(test_url)
        print("Page loaded normally.")

        # 2. Enable network emulation (slow 3G)
        print("Simulating Slow 3G network conditions...")
        driver.execute_cdp_cmd(
            "Network.enable", {}
        )
        driver.execute_cdp_cmd(
            "Network.emulateNetworkConditions",
            {
                "offline": False,
                "latency": 400,  # ms
                "downloadThroughput": 400 * 1024 / 8,  # 400 kbps
                "uploadThroughput": 400 * 1024 / 8,    # 400 kbps
                "connectionType": "cellular3g"
            }
        )
        driver.refresh()
        start = time.time()
        driver.find_element(By.TAG_NAME, "h1")
        load_time = time.time() - start
        print(f"Page loaded under slow 3G in {load_time:.2f}s.")

        # 3. Simulate offline mode
        print("Simulating offline mode...")
        driver.execute_cdp_cmd(
            "Network.emulateNetworkConditions",
            {
                "offline": True,
                "latency": 0,
                "downloadThroughput": 0,
                "uploadThroughput": 0,
                "connectionType": "none"
            }
        )
        try:
            driver.refresh()
            time.sleep(1)
            offline_body = driver.find_element(By.TAG_NAME, "body").text
            print("Offline page content:", repr(offline_body)[:60], "...")
        except Exception as e:
            print("Could not load page while offline as expected.", e)

        # 4. Reset network conditions
        print("Restoring regular network conditions...")
        driver.execute_cdp_cmd(
            "Network.emulateNetworkConditions",
            {
                "offline": False,
                "latency": 0,
                "downloadThroughput": -1,
                "uploadThroughput": -1,
                "connectionType": "ethernet"
            }
        )
        driver.refresh()
        print("Network condition restoration complete.")

    finally:
        driver.quit()

# if __name__ == "__main__":
#     test_network_conditions()

test_network_conditions()


