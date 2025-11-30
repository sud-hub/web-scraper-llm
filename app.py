from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import asyncio
from groq import Groq
import os
from config import GROQ_API_KEY, GROQ_MODEL, NEWS_WEBSITES, MAX_ARTICLES_PER_SITE
from scraper import NewsScraper
from llm_service import LLMService

app = Flask(__name__)
CORS(app)

# Initialize services
if not GROQ_API_KEY:
    print("Warning: GROQ_API_KEY not found. Please set it in your .env file.")
    groq_client = None
    llm_service = None
else:
    groq_client = Groq(api_key=GROQ_API_KEY)
    llm_service = LLMService(groq_client, GROQ_MODEL)

scraper = NewsScraper()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search_news():
    """Handle news search requests"""
    try:
        if not GROQ_API_KEY or not llm_service:
            return jsonify({'error': 'Groq API key not configured. Please set GROQ_API_KEY in your .env file.'}), 500
        
        data = request.get_json()
        user_query = data.get('query', '').strip()
        
        if not user_query:
            return jsonify({'error': 'Query is required'}), 400
        
        # Step 1: Enhance the query using LLM
        enhanced_query = llm_service.enhance_query(user_query)
        
        # Step 2: Scrape news from all websites
        articles = asyncio.run(scraper.scrape_all_sites(enhanced_query))
        
        # Step 3: Generate summary using LLM
        summary = llm_service.generate_summary(articles, user_query)
        
        return jsonify({
            'success': True,
            'original_query': user_query,
            'enhanced_query': enhanced_query,
            'articles': articles,
            'summary': summary,
            'total_articles': len(articles)
        })
    
    except Exception as e:
        print(f"Error in search_news: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'groq_configured': bool(GROQ_API_KEY)
    })

if __name__ == '__main__':
    if not GROQ_API_KEY:
        print("Warning: GROQ_API_KEY not found. Please set it in your .env file.")
    app.run(debug=True, host='0.0.0.0', port=5000)

