import datetime
from newsapi import NewsApiClient
import os
import json

newsapi_key = os.getenv("35c07708e8b94cbb9cdb47a51e50434a")

def extract_live_news(
    q: str = "Artificial Intelligence OR Data Science",
    from_param: str = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7)).strftime("%Y-%m-%d"),
    to: str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
    language: str = "en",
    sort_by: str = "popularity",
    page_size: int = 1,
):
    newsapi = NewsApiClient(api_key="35c07708e8b94cbb9cdb47a51e50434a")
    response = newsapi.get_everything(
        q=q,
        from_param=from_param,
        to=to,
        language=language,
        sort_by=sort_by,
        page_size=page_size,
    )

    articles = response.get("articles", [])
    return json.dumps(articles)

extract_live_news()