import threading
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from src.config import BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY
from src.scraper import scrape_opinion_articles


BROWSERSTACK_URL = (
    f"https://{BROWSERSTACK_USERNAME}:"
    f"{BROWSERSTACK_ACCESS_KEY}"
    "@hub-cloud.browserstack.com/wd/hub"
)


def run_single_test(capabilities):

    options = ChromeOptions()

    for key, value in capabilities.items():
        options.set_capability(key, value)

    driver = webdriver.Remote(
        command_executor=BROWSERSTACK_URL,
        options=options
    )

    print(f"Started BrowserStack session: {driver.session_id}")

    try:
        articles = scrape_opinion_articles(driver)

        print(
            f"Session {driver.session_id} scraped "
            f"{len(articles)} articles successfully."
        )

        # mark session as PASSED on BrowserStack dashboard
        driver.execute_script(
            'browserstack_executor: {"action": "setSessionStatus", '
            '"arguments": {"status":"passed", '
            '"reason": "Scraping, translation and analysis successful"}}'
        )

    except Exception as e:
        print(f"Error in session {driver.session_id}: {e}")

        # mark session as FAILED on BrowserStack dashboard
        driver.execute_script(
            f'browserstack_executor: {{"action": "setSessionStatus", '
            f'"arguments": {{"status":"failed", '
            f'"reason": "{str(e)}"}}}}'
        )

    finally:
        driver.quit()
        print(f"Ended BrowserStack session: {driver.session_id}")


def get_capabilities():

    return [

        {
            "browserName": "chrome",
            "browserVersion": "latest",
            "bstack:options": {
                "os": "Windows",
                "osVersion": "11",
                "sessionName": "Chrome Windows 11 - El Pais Test",
                "buildName": "El Pais Opinion Scraper Build",
                "projectName": "Customer Engineering Assignment"
            }
        },

        {
            "browserName": "firefox",
            "browserVersion": "latest",
            "bstack:options": {
                "os": "OS X",
                "osVersion": "Monterey",
                "sessionName": "Firefox macOS - El Pais Test",
                "buildName": "El Pais Opinion Scraper Build",
                "projectName": "Customer Engineering Assignment"
            }
        },

        {
            "browserName": "edge",
            "browserVersion": "latest",
            "bstack:options": {
                "os": "Windows",
                "osVersion": "10",
                "sessionName": "Edge Windows 10 - El Pais Test",
                "buildName": "El Pais Opinion Scraper Build",
                "projectName": "Customer Engineering Assignment"
            }
        },

        {
            "browserName": "safari",
            "bstack:options": {
                "deviceName": "iPhone 14",
                "realMobile": True,
                "osVersion": "16",
                "sessionName": "iPhone 14 - El Pais Test",
                "buildName": "El Pais Opinion Scraper Build",
                "projectName": "Customer Engineering Assignment"
            }
        },

        {
            "browserName": "chrome",
            "bstack:options": {
                "deviceName": "Samsung Galaxy S23",
                "realMobile": True,
                "osVersion": "13.0",
                "sessionName": "Galaxy S23 - El Pais Test",
                "buildName": "El Pais Opinion Scraper Build",
                "projectName": "Customer Engineering Assignment"
            }
        }
    ]


def run_parallel_tests():

    threads = []
    capabilities_list = get_capabilities()

    for caps in capabilities_list:
        t = threading.Thread(target=run_single_test, args=(caps,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("All parallel BrowserStack tests completed.")
