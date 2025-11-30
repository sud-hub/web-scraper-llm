import asyncio
from typing import List, Dict
from crawl4ai import AsyncWebCrawler
from config import NEWS_WEBSITES, MAX_ARTICLES_PER_SITE, USER_AGENT
import re
from urllib.parse import quote_plus

class NewsScraper:
    """Service for scraping news articles from multiple websites"""
    
    def __init__(self):
        self.websites = NEWS_WEBSITES
        # Patterns to identify article URLs vs non-article URLs
        # These patterns must be followed by additional path content (not just the category)
        self.article_url_patterns = {
            "The Hindu": [
                r'/news/[^/]+/',  # /news/something/
                r'/article[^/]*/[^/]+',  # /article/... or /articles/...
                r'/opinion/[^/]+',
                r'/sport/[^/]+',
                r'/entertainment/[^/]+',
                r'/life/[^/]+',
                r'/business/[^/]+',
                r'/technology/[^/]+',
                r'/science/[^/]+',
                r'/world/[^/]+',
            ],
            "Times of India": [
                r'/news/[^/]+',
                r'/india/[^/]+',
                r'/world/[^/]+',
                r'/business/[^/]+',
                r'/sports/[^/]+',
                r'/entertainment/[^/]+',
                r'/technology/[^/]+',
                r'/articleshow/\d+',  # /articleshow/12345678.cms
            ],
            "Indian Express": [
                r'/article/[^/]+',
                r'/news/[^/]+',
                r'/opinion/[^/]+',
                r'/sports/[^/]+',
                r'/entertainment/[^/]+',
                r'/technology/[^/]+',
                r'/business/[^/]+',
            ],
            "Hindustan Times": [
                r'/news/[^/]+',
                r'/india-news/[^/]+',
                r'/world-news/[^/]+',
                r'/entertainment/[^/]+',
                r'/sports/[^/]+',
                r'/business/[^/]+',
                r'/technology/[^/]+',
            ],
            "NDTV": [
                r'/news/[^/]+',
                r'/india-news/[^/]+',
                r'/world-news/[^/]+',
                r'/latest-news/[^/]+',
                r'/entertainment/[^/]+',
                r'/sports/[^/]+',
                r'/business/[^/]+',
                r'/technology/[^/]+',
            ]
        }
        # Patterns to exclude (non-article URLs)
        self.exclude_patterns = [
            r'/search',
            r'/tag/',
            r'/category/',
            r'/author/',
            r'/video/',
            r'/live/',
            r'/photo/',
            r'/gallery/',
            r'/topic/',
            r'/section/',
            r'/archive/',
            r'/about',
            r'/contact',
            r'/privacy',
            r'/terms',
            r'/subscribe',
            r'/newsletter',
            r'javascript:',
            r'#',
            r'facebook\.com',
            r'twitter\.com',
            r'instagram\.com',
            r'youtube\.com',
            r'linkedin\.com',
            r'/app',
            r'/install',
        ]
    
    async def scrape_site(self, site_config: Dict, query: str) -> List[Dict]:
        """
        Scrape articles from a single news website
        """
        articles = []
        try:
            # Construct search URL
            search_url = site_config['search_url'].format(query=quote_plus(query))
            
            async with AsyncWebCrawler(
                user_agent=USER_AGENT,
                headless=True,
                verbose=False
            ) as crawler:
                result = await crawler.arun(
                    url=search_url,
                    wait_for="body",
                    bypass_cache=True,
                    delay_before_return_html=3.0,  # Wait for dynamic content to load
                    page_timeout=45000,  # 45 seconds timeout
                    js_code="""
                    // Scroll to load lazy content
                    window.scrollTo(0, document.body.scrollHeight);
                    await new Promise(resolve => setTimeout(resolve, 1000));
                    """
                )
                
                if result.success and result.markdown:
                    # Parse the markdown content to extract articles
                    parsed_articles = self._parse_articles(
                        result.markdown,
                        result.html,
                        site_config
                    )
                    articles.extend(parsed_articles[:MAX_ARTICLES_PER_SITE])
        
        except Exception as e:
            print(f"Error scraping {site_config['name']}: {str(e)}")
        
        return articles
    
    def _parse_articles(self, markdown: str, html: str, site_config: Dict) -> List[Dict]:
        """
        Parse scraped content to extract article information using configured selectors
        """
        articles = []
        
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            
            # Use configured selectors first
            selectors = site_config.get('selectors', {})
            article_selector = selectors.get('article', 'article, div')
            
            # Try to find article containers using configured selectors
            article_elements = []
            if article_selector:
                try:
                    # Split selector by comma and try each
                    for selector in article_selector.split(','):
                        selector = selector.strip()
                        if selector:
                            found = soup.select(selector)
                            if found:
                                article_elements.extend(found)
                except:
                    pass
            
            # Fallback: Try common patterns
            if not article_elements:
                article_elements = soup.find_all(['article', 'div'], class_=re.compile(r'article|story|news|item|card', re.I))
            
            # If still no results, look for headings with links
            if not article_elements:
                article_elements = soup.find_all(['h1', 'h2', 'h3', 'h4'])
            
            seen_titles = set()
            
            for element in article_elements[:MAX_ARTICLES_PER_SITE * 3]:  # Get more to filter
                try:
                    # Extract title using configured selectors
                    title = ''
                    link = ''
                    title_selector = selectors.get('title', 'h1 a, h2 a, h3 a')
                    
                    # Try configured title selector first
                    title_elem = None
                    for sel in title_selector.split(','):
                        sel = sel.strip()
                        if sel:
                            found = element.select_one(sel) if hasattr(element, 'select_one') else element.find(sel.split()[0])
                            if found:
                                title_elem = found
                                break
                    
                    # Fallback to finding any link in the element
                    if not title_elem:
                        title_elem = element.find('a') or element
                    
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                        link = title_elem.get('href', '') if title_elem.name == 'a' else (title_elem.find('a').get('href', '') if title_elem.find('a') else '')
                    
                    # Skip if title is too short, already seen, or is a generic category name
                    if not title or len(title) < 15 or title.lower() in seen_titles:
                        continue
                    
                    # Filter out generic category/topic titles
                    generic_titles = [
                        'entertainment', 'technology', 'sports', 'business', 'news',
                        'india', 'world', 'politics', 'opinion', 'lifestyle',
                        'home', 'about', 'contact', 'search', 'more', 'read more',
                        'latest news', 'breaking news', 'top stories', 'trending',
                        'video', 'photos', 'gallery', 'live', 'subscribe'
                    ]
                    title_lower = title.lower().strip()
                    if any(gen in title_lower for gen in generic_titles) and len(title) < 30:
                        continue
                    
                    # Make link absolute if relative
                    if link and not link.startswith('http'):
                        base_url = site_config['base_url']
                        if link.startswith('/'):
                            link = base_url + link
                        else:
                            link = base_url + '/' + link
                    elif not link:
                        # Try to find link in the element
                        link_elem = element.find('a', href=True)
                        if link_elem:
                            link = link_elem.get('href', '')
                            if link and not link.startswith('http'):
                                base_url = site_config['base_url']
                                if link.startswith('/'):
                                    link = base_url + link
                                else:
                                    link = base_url + '/' + link
                    
                    # Extract summary/content using configured selectors
                    summary = ''
                    summary_selector = selectors.get('summary', 'p')
                    for sel in summary_selector.split(','):
                        sel = sel.strip()
                        if sel:
                            summary_elem = element.select_one(sel) if hasattr(element, 'select_one') else element.find(sel.split()[0])
                            if summary_elem:
                                summary = summary_elem.get_text(strip=True)
                                if summary:
                                    break
                    
                    # Fallback summary extraction
                    if not summary:
                        summary_elem = element.find(['p', 'div'], class_=re.compile(r'summary|excerpt|description|intro', re.I))
                        if summary_elem:
                            summary = summary_elem.get_text(strip=True)
                        else:
                            # Get first paragraph
                            p_elem = element.find('p')
                            if p_elem:
                                summary = p_elem.get_text(strip=True)
                    
                    # Extract date using configured selectors
                    date = ''
                    date_selector = selectors.get('date', 'time, span.date')
                    for sel in date_selector.split(','):
                        sel = sel.strip()
                        if sel:
                            date_elem = element.select_one(sel) if hasattr(element, 'select_one') else element.find(sel.split()[0])
                            if date_elem:
                                date = date_elem.get_text(strip=True)
                                if date:
                                    break
                    
                    # Fallback date extraction
                    if not date:
                        date_elem = element.find(['time', 'span'], class_=re.compile(r'date|time|published', re.I))
                        if date_elem:
                            date = date_elem.get_text(strip=True)
                    
                    # Final validation: must have valid link and meaningful title
                    if title and link and self._is_valid_article_url(link, site_config['name']):
                        articles.append({
                            'title': title,
                            'link': link,
                            'summary': summary[:300] if summary else '',
                            'content': summary[:500] if summary else '',
                            'date': date,
                            'source': site_config['name'],
                            'source_url': site_config['base_url']
                        })
                        seen_titles.add(title.lower())
                
                except Exception as e:
                    continue
            
            # Fallback: Parse from markdown if HTML parsing fails
            if not articles and markdown:
                articles = self._parse_from_markdown(markdown, site_config)
        
        except Exception as e:
            print(f"Error parsing articles from {site_config['name']}: {str(e)}")
            # Fallback to markdown parsing
            if markdown:
                articles = self._parse_from_markdown(markdown, site_config)
        
        return articles[:MAX_ARTICLES_PER_SITE]
    
    def _parse_from_markdown(self, markdown: str, site_config: Dict) -> List[Dict]:
        """
        Fallback method to parse articles from markdown content
        """
        articles = []
        lines = markdown.split('\n')
        
        current_title = None
        current_content = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check if line is a heading (title)
            if line.startswith('#') or (len(line) > 20 and line[0].isupper()):
                if current_title and current_content:
                    articles.append({
                        'title': current_title,
                        'link': site_config['base_url'],
                        'summary': ' '.join(current_content)[:300],
                        'content': ' '.join(current_content)[:500],
                        'date': '',
                        'source': site_config['name'],
                        'source_url': site_config['base_url']
                    })
                
                current_title = line.lstrip('#').strip()
                current_content = []
            else:
                current_content.append(line)
            
            if len(articles) >= MAX_ARTICLES_PER_SITE:
                break
        
        # Add last article
        if current_title and current_content:
            articles.append({
                'title': current_title,
                'link': site_config['base_url'],
                'summary': ' '.join(current_content)[:300],
                'content': ' '.join(current_content)[:500],
                'date': '',
                'source': site_config['name'],
                'source_url': site_config['base_url']
            })
        
        return articles
    
    async def scrape_all_sites(self, query: str) -> List[Dict]:
        """
        Scrape articles from all configured news websites concurrently
        """
        tasks = [self.scrape_site(site, query) for site in self.websites]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        all_articles = []
        for result in results:
            if isinstance(result, list):
                all_articles.extend(result)
            elif isinstance(result, Exception):
                print(f"Scraping error: {str(result)}")
        
        # Remove duplicates based on title similarity
        unique_articles = self._remove_duplicates(all_articles)
        
        return unique_articles
    
    def _is_valid_article_url(self, url: str, site_name: str) -> bool:
        """
        Validate if a URL is a valid article URL (not navigation, category, etc.)
        """
        if not url or url == '#' or url.startswith('javascript:') or url.startswith('mailto:'):
            return False
        
        # Check exclude patterns first
        for pattern in self.exclude_patterns:
            if re.search(pattern, url, re.I):
                return False
        
        # Check if URL matches article patterns for this site
        article_patterns = self.article_url_patterns.get(site_name, [])
        if article_patterns:
            for pattern in article_patterns:
                if re.search(pattern, url, re.I):
                    return True
            # If no pattern matches, it's likely not an article
            return False
        
        # If no patterns defined for site, do basic validation
        # Exclude if it's just the base URL or common non-article paths
        if url == self._get_base_url(site_name) or url.endswith('/'):
            return False
        
        # Must have some path beyond the domain
        parsed = url.split('/')
        if len(parsed) < 4:  # http://domain.com/path
            return False
        
        return True
    
    def _get_base_url(self, site_name: str) -> str:
        """Get base URL for a site"""
        for site in self.websites:
            if site['name'] == site_name:
                return site['base_url']
        return ''
    
    def _remove_duplicates(self, articles: List[Dict]) -> List[Dict]:
        """
        Remove duplicate articles based on title similarity and URL
        """
        unique_articles = []
        seen_titles_lower = set()
        seen_urls = set()
        
        for article in articles:
            title_lower = article.get('title', '').lower().strip()
            url = article.get('link', '').lower().strip()
            
            # Skip if duplicate title or URL
            if title_lower in seen_titles_lower or url in seen_urls:
                continue
            
            # Skip if title is too generic (likely navigation)
            generic_titles = ['home', 'about', 'contact', 'search', 'more', 'read more', 
                            'entertainment', 'technology', 'sports', 'business', 'news']
            if title_lower in generic_titles or len(title_lower) < 15:
                continue
            
            unique_articles.append(article)
            seen_titles_lower.add(title_lower)
            if url:
                seen_urls.add(url)
        
        return unique_articles

