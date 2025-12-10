"""
Simple script to demonstrate Selenium Grid workflow, including instructions on how to
set up Selenium Grid on your local machine or a remote server.

Steps:
1. Setup Selenium Grid (Standalone mode, for simplicity).
2. Run a Selenium test that connects to the Grid.

---

STEP 1: SETUP SELENIUM GRID

- Method A: Docker (Recommended if you have Docker installed)

    # Pull and run the Selenium Standalone Chrome (includes Hub and Node)
    docker run -d -p 4444:4444 --name selenium-grid selenium/standalone-chrome

- Method B: Download and run Selenium Standalone Jar

    1. Download Selenium Grid jar from: https://www.selenium.dev/downloads/
    2. Download compatible browser driver (e.g., chromedriver).
    3. Run (example, using Chrome):

        java -jar selenium-server-<version>.jar standalone

    # Accessible at: http://localhost:4444/ui

---

STEP 2: Run this script (connects to Selenium Grid)

This script connects to the running Selenium Grid server at http://localhost:4444/wd/hub.
Edit 'grid_url' if your grid runs elsewhere (e.g., remote server).
"""

from selenium import webdriver
from selenium.webdriver.common.by import By

def run_grid_demo():
    # Replace with your Grid Hub URL if running on a remote server
    grid_url = "http://localhost:4444/wd/hub"

    # Example Chrome capabilities (can use Firefox, Edge, etc.)
    capabilities = {
        "browserName": "chrome"
    }

    # Create a Remote WebDriver session on the Grid
    driver = webdriver.Remote(
        command_executor=grid_url,
        desired_capabilities=capabilities
    )

    try:
        driver.get("https://www.example.com")
        print("Page title is:", driver.title)
        # Example: Find the <h1> element text
        h1 = driver.find_element(By.TAG_NAME, "h1")
        print("Main heading:", h1.text)
    finally:
        driver.quit()

if __name__ == "__main__":
    run_grid_demo()

