from src.driver_factory import create_local_driver
from src.scraper import scrape_opinion_articles
from src.translator import translate_titles
from src.analyzer import analyze_repeated_words
from src.browserstack_runner import run_parallel_tests



def main():
    driver = create_local_driver()

    print("Scraping first 5 opinion articles...\n")
    articles = scrape_opinion_articles(driver)

    driver.quit()

    print("\n==============================")
    print("ORIGINAL ARTICLES (SPANISH)")
    print("==============================\n")

    for i, article in enumerate(articles, 1):
        print(f"\nArticle {i} Title:")
        print(article["title"])
        print("\nContent:\n")
        print(article["content"])
        print("\n" + "-" * 100)

    print("\n==============================")
    print("TRANSLATING TITLES")
    print("==============================\n")

    translated_titles = translate_titles(articles)

    print("\nTranslated Titles (English):\n")
    for title in translated_titles:
        print(title)

    print("\n==============================")
    print("WORD FREQUENCY ANALYSIS")
    print("==============================\n")

    repeated = analyze_repeated_words(translated_titles)

    if repeated:
        print("Repeated Words (>2 occurrences):")
        for word, count in repeated.items():
            print(f"{word}: {count}")
    else:
        print("No words repeated more than twice.")

    print("\n====================================")
    print("Starting BrowserStack Parallel Tests")
    print("====================================\n")

    run_parallel_tests()

if __name__ == "__main__":
    main()


