from groq import Groq
from typing import List, Dict

class LLMService:
    """Service for interacting with Groq API and open source LLMs"""
    
    def __init__(self, groq_client: Groq, model: str):
        self.client = groq_client
        self.model = model
    
    def enhance_query(self, user_query: str) -> str:
        """
        Enhance the user's query to make it more effective for web scraping
        without losing the original meaning
        """
        prompt = f"""You are a search query optimizer. Enhance the following news search query to make it more effective for web scraping while preserving the exact original meaning and intent. Return only the enhanced query, nothing else.

Original query: {user_query}

Enhanced query:"""
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that optimizes search queries for news articles."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=100
            )
            
            enhanced = completion.choices[0].message.content.strip()
            # Fallback to original if enhancement fails
            return enhanced if enhanced else user_query
            
        except Exception as e:
            print(f"Error enhancing query: {str(e)}")
            return user_query
    
    def generate_summary(self, articles: List[Dict], original_query: str) -> str:
        """
        Generate a comprehensive summary of the scraped articles
        """
        if not articles:
            return "No articles found for the given query."
        
        # Prepare article content for summarization
        article_texts = []
        for article in articles[:10]:  # Limit to 10 articles to stay within token limits
            article_info = f"Source: {article.get('source', 'Unknown')}\n"
            article_info += f"Title: {article.get('title', 'N/A')}\n"
            article_info += f"Content: {article.get('content', article.get('summary', ''))[:500]}\n"
            article_info += "---\n"
            article_texts.append(article_info)
        
        articles_content = "\n".join(article_texts)
        
        prompt = f"""Based on the following news articles about "{original_query}", provide a comprehensive and accurate summary. Include key facts, different perspectives if present, and cite the sources. Keep the summary concise but informative (around 200-300 words).

Articles:
{articles_content}

Summary:"""
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a news summarization expert. Provide accurate, well-structured summaries with proper source citations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=500
            )
            
            return completion.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Error generating summary: {str(e)}")
            return f"Summary generation failed: {str(e)}"

