from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()

tavely_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool 
def web_search(query : str)->str:
    """Search the web for recent and reliable information on a topic. Return Tiltles, URLs and snippets."""
    result = tavely_client.search(query = query, max_results = 5)
    out = []

    for r in result['results']:
        out.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n")
        
    return "\n----\n".join(out)

@tool
def scrape_url(url : str)->str:
    """Scrape the content of a web page and return the text."""
    try:
        response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(response.text, 'html.parser')
        for tag in soup(['script', 'style', 'header', 'footer', 'nav']):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]  # Return the first 2000 characters of the text
    except Exception as e:
        return f"Error scraping the web page: {str(e)}"

