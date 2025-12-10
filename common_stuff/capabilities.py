"""
Handy Selenium Desired Capabilities Examples

This file provides example desired capabilities dictionaries for various Selenium use cases.
Pass these dictionaries to your driver (as desired_capabilities=... in legacy Selenium, or via options.set_capability for new style).
"""

# --- Chrome Capabilities Examples ---

chrome_basic = {
    "browserName": "chrome",
    "platform": "ANY",
}

chrome_headless = {
    "browserName": "chrome",
    "goog:chromeOptions": {
        "args": ["--headless", "--disable-gpu"]
    },
    "acceptInsecureCerts": True
}

chrome_custom_download = {
    "browserName": "chrome",
    "goog:chromeOptions": {
        "prefs": {
            "download.default_directory": "/tmp",   # Change as needed
            "download.prompt_for_download": False,
            "profile.default_content_settings.popups": 0,
        },
        "args": ["--window-size=1400,900"]
    }
}

chrome_mobile_emulation = {
    "browserName": "chrome",
    "goog:chromeOptions": {
        "mobileEmulation": {
            "deviceName": "iPhone X"
        }
    }
}

# --- Firefox Capabilities Examples ---

firefox_basic = {
    "browserName": "firefox",
    "platform": "ANY",
}

firefox_headless = {
    "browserName": "firefox",
    "moz:firefoxOptions": {
        "args": ["-headless"]
    }
}

firefox_accept_insecure = {
    "browserName": "firefox",
    "acceptInsecureCerts": True
}

# --- Remote Grid Capabilities Examples ---

selenium_grid_chrome = {
    "browserName": "chrome",
    "platform": "LINUX",
    "goog:chromeOptions": {
        "args": ["--disable-dev-shm-usage"]
    }
}

# --- Examples for Edge and Safari ---

edge_capabilities = {
    "browserName": "MicrosoftEdge",
    "platform": "WINDOWS",
}

safari_capabilities = {
    "browserName": "safari",
    "platform": "MAC",
    "acceptInsecureCerts": True
}

# ---- Example use in driver initialization (pseudocode) ----
# from selenium import webdriver
# driver = webdriver.Remote(
#     command_executor="http://grid-server:4444/wd/hub",
#     desired_capabilities=chrome_headless
# )

# New Selenium (4+) style:
# from selenium.webdriver import ChromeOptions
# options = ChromeOptions()
# for k, v in chrome_headless.get("goog:chromeOptions", {}).items():
#     options.add_experimental_option(k, v)
# driver = webdriver.Chrome(options=options)

