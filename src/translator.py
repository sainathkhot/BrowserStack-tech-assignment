import requests
from src.config import RAPIDAPI_KEY, RAPIDAPI_HOST, TRANSLATE_URL


def translate_titles(articles):
    translated_titles = []

    headers = {
        "content-type": "application/json",
        "x-rapidapi-host": RAPIDAPI_HOST,
        "x-rapidapi-key": RAPIDAPI_KEY
    }

    for article in articles:
        title = article["title"]

        # Defensive check
        if not title.strip():
            translated_titles.append("No title available")
            continue

        payload = {
            "from": "es",
            "to": "en",
            "text": title
        }

        try:
            response = requests.post(
                TRANSLATE_URL,
                json=payload,
                headers=headers,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            # Some APIs return "trans", some return "text"
            translated_text = data.get("trans") or data.get("text")

            if translated_text:
                translated_titles.append(translated_text)
            else:
                translated_titles.append(title)

        except Exception as e:
            print(f"Translation failed for: {title}")
            print(e)
            translated_titles.append(title)

    return translated_titles
