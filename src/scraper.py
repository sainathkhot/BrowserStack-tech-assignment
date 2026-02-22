import os
import time
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.config import BASE_URL


def remove_consent_overlay(driver):
    # remove overlay via JS (stronger than clicking)
    driver.execute_script("""
        let modal = document.querySelector('[id*="didomi"], [class*="didomi"]');
        if (modal) { modal.remove(); }

        let backdrop = document.querySelector('[class*="overlay"], [class*="backdrop"]');
        if (backdrop) { backdrop.remove(); }

        document.body.style.overflow = "auto";
    """)


def scrape_opinion_articles(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)
    time.sleep(3)

    remove_consent_overlay(driver)

    # ensure Spanish version
    html_lang = driver.find_element(By.TAG_NAME, "html").get_attribute("lang")
    if "es" not in html_lang:
        raise Exception("Website is not displayed in Spanish")

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "h2 a")))

    article_elements = driver.find_elements(By.CSS_SELECTOR, "h2 a")

    article_links = []
    for element in article_elements:
        link = element.get_attribute("href")
        if link and link.startswith("https://elpais.com"):
            article_links.append(link)

    article_links = list(dict.fromkeys(article_links))[:5]

    print(f"Found {len(article_links)} valid article links.")

    results = []

    for index, link in enumerate(article_links):
        try:
            driver.get(link)
            time.sleep(2)

            remove_consent_overlay(driver)

            wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))

            # extract correct title
            title = driver.find_element(By.TAG_NAME, "h1").text.strip()


            paragraphs = driver.find_elements(
                By.CSS_SELECTOR,
                "div[data-dtm-region='articulo_cuerpo'] p"
            )

            # fallback 1
            if not paragraphs:
                paragraphs = driver.find_elements(
                    By.CSS_SELECTOR,
                    "div[itemprop='articleBody'] p"
                )

            # fallback 2
            if not paragraphs:
                paragraphs = driver.find_elements(
                    By.CSS_SELECTOR,
                    "article p"
                )

            content = "\n".join([p.text for p in paragraphs if p.text.strip()])

            if not content.strip():
                try:
                    article_container = driver.find_element(By.TAG_NAME, "article")
                    content = article_container.text
                except:
                    content = "Content not available"


            try:
                image = driver.find_element(By.CSS_SELECTOR, "figure img")
                image_url = image.get_attribute("src")

                if image_url and image_url.startswith("http"):
                    os.makedirs("images", exist_ok=True)
                    img_data = requests.get(image_url).content
                    with open(f"images/article_{index+1}.jpg", "wb") as f:
                        f.write(img_data)
                    print(f"Image saved for article {index+1}")
            except:
                print(f"No valid cover image found for article {index+1}")

            results.append({
                "title": title,
                "content": content
            })

        except Exception as e:
            print(f"Error scraping article {index+1}: {e}")

    return results
