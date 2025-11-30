# Quick Setup Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Install Playwright Browsers

Crawl4AI requires Playwright browsers to be installed:

```bash
playwright install
```

Or if you prefer to install only Chromium:

```bash
playwright install chromium
```

## Step 3: Get Groq API Key

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the API key

## Step 4: Create .env File

Create a file named `.env` in the root directory with the following content:

```env
GROQ_API_KEY=your_actual_api_key_here
DEBUG=False
```

Replace `your_actual_api_key_here` with the API key you obtained from Groq Console.

## Step 5: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Step 6: Open in Browser

Navigate to `http://localhost:5000` in your web browser and start searching for news!

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'crawl4ai'"
- Make sure you've installed all requirements: `pip install -r requirements.txt`

### Error: "Playwright browser not found"
- Run: `playwright install`

### Error: "GROQ_API_KEY not found"
- Make sure you've created a `.env` file in the root directory
- Verify the API key is correct and doesn't have extra spaces

### Scraping returns no results
- Some websites may have changed their structure
- Check your internet connection
- Try a different search query
- Some sites may have anti-scraping measures

### Rate limit errors from Groq API
- The free tier has rate limits
- Wait a few minutes and try again
- Consider upgrading your Groq API plan

