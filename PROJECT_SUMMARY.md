# Project Summary

## Overview
This project implements an AI-powered news scraper that searches through India's top 5 reliable news platforms and provides accurate information with references and AI-generated summaries.

## Key Features Implemented

### 1. AI-Enhanced Query Processing
- Uses DeepSeek R1 Distill Llama 70B model via Groq API
- Enhances user queries without losing original meaning
- Optimizes search queries for better web scraping results

### 2. Multi-Source News Scraping
- Scrapes from 5 major Indian news platforms:
  - The Hindu
  - Times of India
  - Indian Express
  - Hindustan Times
  - NDTV
- Concurrent scraping for faster results
- Intelligent article parsing and deduplication

### 3. AI-Powered Summarization
- Generates comprehensive summaries using DeepSeek LLM
- Includes source citations
- Provides key facts and different perspectives

### 4. Professional User Interface
- Modern, responsive design
- Smooth animations and transitions
- Source filtering capabilities
- Real-time loading indicators
- Error handling and user feedback

## Technical Implementation

### Backend (Flask)
- **app.py**: Main Flask application with API endpoints
- **scraper.py**: Crawl4AI-based web scraping service
- **llm_service.py**: Groq API integration for LLM operations
- **config.py**: Centralized configuration

### Frontend
- **templates/index.html**: Main HTML template
- **static/css/style.css**: Professional styling
- **static/js/app.js**: Frontend logic and API interactions

### Key Technologies
- **Crawl4AI**: Web scraping and crawling
- **Groq API**: Access to DeepSeek models
- **Flask**: Web framework
- **Playwright**: Browser automation (via Crawl4AI)
- **BeautifulSoup4**: HTML parsing

## Project Flow

1. User enters a news topic query
2. System enhances the query using DeepSeek LLM
3. Concurrently scrapes all 5 news websites
4. Parses and deduplicates articles
5. Generates AI summary from collected articles
6. Displays results in professional UI with source references

## File Structure

```
News_web_scraper/
├── app.py                 # Flask application
├── scraper.py             # Web scraping logic
├── llm_service.py         # LLM operations
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── README.md             # Main documentation
├── SETUP.md              # Setup instructions
├── .gitignore            # Git ignore rules
├── templates/
│   └── index.html        # Main template
└── static/
    ├── css/
    │   └── style.css     # Styles
    └── js/
        └── app.js        # Frontend logic
```

## Setup Requirements

1. Python 3.8+
2. Groq API Key
3. Install dependencies: `pip install -r requirements.txt`
4. Install Playwright: `playwright install`
5. Create `.env` file with `GROQ_API_KEY`

## Usage

1. Start server: `python app.py`
2. Open browser: `http://localhost:5000`
3. Enter search query
4. View results with summary and articles

## Notes

- The scraper respects website structures and uses appropriate delays
- Error handling is implemented at all levels
- The UI is fully responsive and works on mobile devices
- All articles include proper source attribution
- Rate limiting considerations are built-in

