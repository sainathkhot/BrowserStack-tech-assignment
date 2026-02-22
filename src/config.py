import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://elpais.com/opinion/"
HEADLESS = False

# RapidAPI
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST")
TRANSLATE_URL = "https://google-translate113.p.rapidapi.com/api/v1/translator/text"

# BrowserStack
BROWSERSTACK_USERNAME = os.getenv("BROWSERSTACK_USERNAME")
BROWSERSTACK_ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY")

BROWSERSTACK_URL = (
    f"https://{BROWSERSTACK_USERNAME}:"
    f"{BROWSERSTACK_ACCESS_KEY}"
    "@hub-cloud.browserstack.com/wd/hub"
)
