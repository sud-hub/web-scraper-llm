# India News Scraper - AI-Powered News Search

A professional web application that scrapes news from India's top 5 reliable news platforms and provides AI-generated summaries using DeepSeek model via Groq API.

## Features

- **AI-Enhanced Search**: Automatically enhances user queries using DeepSeek LLM without losing original meaning
- **Multi-Source Scraping**: Scrapes from top 5 Indian news platforms:
  - The Hindu
  - Times of India
  - Indian Express
  - Hindustan Times
  - NDTV
- **AI Summarization**: Generates comprehensive summaries using DeepSeek R1 model
- **Professional UI**: Modern, responsive interface with smooth animations
- **Source References**: All articles include proper source attribution and links

## Tech Stack

- **Backend**: Flask (Python)
- **Web Scraping**: Crawl4AI
- **LLM**: DeepSeek Chat via Groq API
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Browser Automation**: Playwright (via Crawl4AI)

## Prerequisites

- Python 3.8 or higher
- Groq API Key ([Get it here](https://console.groq.com/))

## Installation

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/sud-hub/web-scraper-llm
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers** (required by Crawl4AI):
   ```bash
   playwright install
   ```

4. **Set up environment variables**:
   
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   DEBUG=False
   ```
   
   Replace `your_groq_api_key_here` with your actual Groq API key from [Groq Console](https://console.groq.com/).

## Usage

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Enter a news topic** in the search box and click "Search"

4. **View results**:
   - See the enhanced query used for searching
   - Read the AI-generated summary
   - Browse articles from different news sources
   - Filter articles by source
   - Click "Read More" to view full articles

## Project Structure

```
News_web_scraper/
├── app.py                 # Flask application and API routes
├── scraper.py             # News scraping logic using Crawl4AI
├── llm_service.py         # Groq API integration for LLM operations
├── config.py              # Configuration and settings
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this)
├── README.md              # This file
├── templates/
│   └── index.html         # Main HTML template
└── static/
    ├── css/
    │   └── style.css      # Stylesheet
    └── js/
        └── app.js         # Frontend JavaScript
```

## How It Works

1. **User Input**: User enters a news topic query
2. **Query Enhancement**: The system uses DeepSeek LLM to enhance the query while preserving the original meaning
3. **Web Scraping**: Crawl4AI scrapes relevant articles from all 5 news websites concurrently
4. **Data Processing**: Articles are parsed, deduplicated, and organized
5. **Summary Generation**: DeepSeek LLM generates a comprehensive summary based on all scraped articles
6. **Display**: Results are presented in a professional UI with source references

## Configuration

You can customize the news websites and scraping behavior in `config.py`:

- `NEWS_WEBSITES`: List of news websites to scrape
- `MAX_ARTICLES_PER_SITE`: Maximum articles to fetch per website
- `SCRAPING_TIMEOUT`: Timeout for scraping operations
- `GROQ_MODEL`: DeepSeek model to use (default: "deepseek-chat")

## API Endpoints

- `GET /`: Main application page
- `POST /api/search`: Search for news articles
  - Request body: `{"query": "your search query"}`
  - Response: JSON with articles, summary, and metadata
- `GET /api/health`: Health check endpoint

## Troubleshooting

### Issue: "GROQ_API_KEY not found"
- Make sure you've created a `.env` file with your Groq API key
- Verify the key is correct and has proper permissions

### Issue: Playwright browser not found
- Run `playwright install` to install required browsers

### Issue: Scraping fails for some websites
- Some websites may have anti-scraping measures
- Check your internet connection
- Websites may have changed their structure (update selectors in `config.py`)

### Issue: Rate limiting errors
- Groq API has rate limits on free tier
- Implement delays between requests if needed
- Consider upgrading your Groq API plan

## Ethical Considerations

- Always respect websites' `robots.txt` files
- Implement rate limiting to avoid overloading servers
- Use scraped data responsibly and in accordance with terms of service
- Provide proper attribution to original sources

## License

This project is for educational purposes. Please ensure compliance with the terms of service of the websites you scrape.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Acknowledgments

- [Crawl4AI](https://github.com/unclecode/crawl4ai) for web scraping capabilities
- [Groq](https://groq.com/) for providing access to DeepSeek models
- News websites for providing valuable content

