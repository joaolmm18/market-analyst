import requests
from newspaper import Article, ArticleException
from datetime import datetime, timedelta

def fetch_articles():
    now = datetime.now()
    yesterday = now - timedelta(hours=24)

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": "forex OR currency market",
        "from": yesterday.isoformat(),
        "language": "en",
        "sortBy": "publishedAt",
        "apiKey": "35c07708e8b94cbb9cdb47a51e50434a"
    }

    response = requests.get(url, params=params)

    data = response.json()
    articles = data["articles"]

    processed_urls = set()
    processed_titles = set()

    for article in articles:

        try:
            article_url = article["url"]
            article_title = article["title"]

            article = Article(article_url)

            if article_url in processed_urls or article_title in processed_titles:
                print(f"Skipping already processed article: {article_title}", "\n")
                continue

            processed_urls.add(article_url)
            processed_titles.add(article_title)

            check = article.download()
            article.parse()

            print(article.title)
            print(article.url, "\n")

        except ArticleException as e:
            print(f"Skipping article: {article.title}")
            print(f"Exception: {e}", "\n")

fetch_articles()