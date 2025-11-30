// API Configuration
const API_BASE_URL = '';

// DOM Elements
const searchInput = document.getElementById('searchInput');
const searchBtn = document.getElementById('searchBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const resultsSection = document.getElementById('resultsSection');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const originalQuery = document.getElementById('originalQuery');
const enhancedQuery = document.getElementById('enhancedQuery');
const summaryContent = document.getElementById('summaryContent');
const articlesContainer = document.getElementById('articlesContainer');
const articleCount = document.getElementById('articleCount');
const filterButtons = document.querySelectorAll('.filter-btn');

// State
let currentArticles = [];
let currentFilter = 'all';

// Event Listeners
searchBtn.addEventListener('click', handleSearch);
searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        handleSearch();
    }
});

filterButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        filterButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.filter;
        displayArticles(currentArticles);
    });
});

// Search Handler
async function handleSearch() {
    const query = searchInput.value.trim();
    
    if (!query) {
        showError('Please enter a search query');
        return;
    }
    
    // Reset UI
    hideError();
    hideResults();
    showLoading();
    disableSearch();
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/search`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: query })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to fetch news');
        }
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            throw new Error(data.error || 'Unknown error occurred');
        }
        
    } catch (error) {
        console.error('Search error:', error);
        showError(error.message || 'An error occurred while searching. Please try again.');
    } finally {
        hideLoading();
        enableSearch();
    }
}

// Display Results
function displayResults(data) {
    // Update query info
    originalQuery.textContent = data.original_query || '';
    enhancedQuery.textContent = data.enhanced_query || '';
    
    // Update summary
    summaryContent.textContent = data.summary || 'No summary available.';
    
    // Store articles
    currentArticles = data.articles || [];
    
    // Update article count
    articleCount.textContent = `(${currentArticles.length})`;
    
    // Display articles
    displayArticles(currentArticles);
    
    // Show results
    showResults();
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Display Articles
function displayArticles(articles) {
    articlesContainer.innerHTML = '';
    
    if (articles.length === 0) {
        articlesContainer.innerHTML = `
            <div style="grid-column: 1 / -1; text-align: center; padding: 3rem; color: var(--text-secondary);">
                <i class="fas fa-inbox" style="font-size: 3rem; margin-bottom: 1rem; opacity: 0.5;"></i>
                <p>No articles found. Try a different search query.</p>
            </div>
        `;
        return;
    }
    
    // Filter articles
    let filteredArticles = articles;
    if (currentFilter !== 'all') {
        const filterMap = {
            'the-hindu': 'The Hindu',
            'times-of-india': 'Times of India',
            'indian-express': 'Indian Express',
            'hindustan-times': 'Hindustan Times',
            'ndtv': 'NDTV'
        };
        
        const sourceName = filterMap[currentFilter];
        filteredArticles = articles.filter(article => 
            article.source === sourceName
        );
    }
    
    // Create article cards
    filteredArticles.forEach(article => {
        const card = createArticleCard(article);
        articlesContainer.appendChild(card);
    });
}

// Create Article Card
function createArticleCard(article) {
    const card = document.createElement('div');
    card.className = 'article-card';
    
    const source = article.source || 'Unknown Source';
    const title = article.title || 'No Title';
    const summary = article.summary || article.content || 'No summary available.';
    const link = article.link || article.source_url || '#';
    const date = article.date || '';
    
    card.innerHTML = `
        <div class="article-source">${escapeHtml(source)}</div>
        <h3 class="article-title">${escapeHtml(title)}</h3>
        <p class="article-summary">${escapeHtml(summary)}</p>
        <div class="article-footer">
            ${date ? `<span><i class="fas fa-clock"></i> ${escapeHtml(date)}</span>` : '<span></span>'}
            <a href="${link}" target="_blank" rel="noopener noreferrer" class="article-link">
                Read More <i class="fas fa-external-link-alt"></i>
            </a>
        </div>
    `;
    
    return card;
}

// UI Helper Functions
function showLoading() {
    loadingIndicator.classList.remove('hidden');
    updateLoadingSteps(0);
    
    // Simulate progress
    setTimeout(() => updateLoadingSteps(1), 1000);
    setTimeout(() => updateLoadingSteps(2), 2000);
}

function hideLoading() {
    loadingIndicator.classList.add('hidden');
}

function updateLoadingSteps(activeIndex) {
    const steps = document.querySelectorAll('.loading-steps .step');
    steps.forEach((step, index) => {
        if (index <= activeIndex) {
            step.classList.add('active');
        } else {
            step.classList.remove('active');
        }
    });
}

function showResults() {
    resultsSection.classList.remove('hidden');
}

function hideResults() {
    resultsSection.classList.add('hidden');
}

function showError(message) {
    errorText.textContent = message;
    errorMessage.classList.remove('hidden');
    errorMessage.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function hideError() {
    errorMessage.classList.add('hidden');
}

function disableSearch() {
    searchBtn.disabled = true;
    searchInput.disabled = true;
    searchBtn.innerHTML = '<span class="btn-text">Searching...</span><i class="fas fa-spinner fa-spin"></i>';
}

function enableSearch() {
    searchBtn.disabled = false;
    searchInput.disabled = false;
    searchBtn.innerHTML = '<span class="btn-text">Search</span><i class="fas fa-arrow-right"></i>';
}

// Utility Functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Check API health
    fetch(`${API_BASE_URL}/api/health`)
        .then(res => res.json())
        .then(data => {
            if (!data.groq_configured) {
                showError('Warning: Groq API key not configured. Please set GROQ_API_KEY in your .env file.');
            }
        })
        .catch(err => {
            console.error('Health check failed:', err);
        });
});

