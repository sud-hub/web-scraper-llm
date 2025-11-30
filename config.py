import os
from dotenv import load_dotenv

load_dotenv()

# Groq API Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_MODEL = "llama-3.1-8b-instant"  # Using DeepSeek Chat model (most reliable and widely available)
# Alternative models you can try:
# "deepseek-r1-distill-qwen-32b" - For reasoning tasks (if available)
# "llama-3.1-70b-versatile" - Alternative high-performance model

# News Websites Configuration
NEWS_WEBSITES = [
    {
        "name": "The Hindu",
        "base_url": "https://www.thehindu.com",
        "search_url": "https://www.thehindu.com/search/?q={query}",
        "selectors": {
            "article": "div.story-card, article, .story-card-news",
            "title": "h3 a, h2 a, h1 a, .story-card-news h3 a",
            "link": "h3 a, h2 a, h1 a, .story-card-news h3 a",
            "summary": "p.summary, div.summary, p, .story-card-news p",
            "date": "span.publish-time, time, .dateline"
        }
    },
    {
        "name": "Times of India",
        "base_url": "https://timesofindia.indiatimes.com",
        "search_url": "https://timesofindia.indiatimes.com/topic/{query}",
        "selectors": {
            "article": "div.article, div.w_tle, .article, .list5",
            "title": "span.w_tle a, h2 a, h3 a, .w_tle a",
            "link": "span.w_tle a, h2 a, h3 a, .w_tle a",
            "summary": "p.summary, p, .summary",
            "date": "span.time, .time, .meta"
        }
    },
    {
        "name": "Indian Express",
        "base_url": "https://indianexpress.com",
        "search_url": "https://indianexpress.com/?s={query}",
        "selectors": {
            "article": "article, .story",
            "title": "h2 a, h3 a, h1 a",
            "link": "h2 a, h3 a, h1 a",
            "summary": "p, .synopsis",
            "date": "span.date, time"
        }
    },
    {
        "name": "Hindustan Times",
        "base_url": "https://www.hindustantimes.com",
        "search_url": "https://www.hindustantimes.com/search?q={query}",
        "selectors": {
            "article": "div.media-object, article, .story, .cardHolder, .listingNew",
            "title": "h3 a, h2 a, h1 a, .cardHolder h3 a, .listingNew h3 a",
            "link": "h3 a, h2 a, h1 a, .cardHolder h3 a, .listingNew h3 a",
            "summary": "p, .summary, .cardHolder p",
            "date": "span.date, time, .dateTime"
        }
    },
    {
        "name": "NDTV",
        "base_url": "https://www.ndtv.com",
        "search_url": "https://www.ndtv.com/search?searchtext={query}",
        "selectors": {
            "article": "div.news_Itm, article, .story, .news_Itm, .lisingNews",
            "title": "h2 a, h3 a, h1 a, .news_Itm h2 a, .lisingNews h2 a",
            "link": "h2 a, h3 a, h1 a, .news_Itm h2 a, .lisingNews h2 a",
            "summary": "p, .story-intro, .news_Itm p",
            "date": "span.posted-by, time, .posted-by"
        }
    }
]

# Scraping Configuration
MAX_ARTICLES_PER_SITE = 5
SCRAPING_TIMEOUT = 30
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

